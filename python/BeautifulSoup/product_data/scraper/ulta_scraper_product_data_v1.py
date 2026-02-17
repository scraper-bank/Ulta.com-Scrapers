import requests
from bs4 import BeautifulSoup, Tag
from urllib.parse import urlencode, urljoin
import json
import re
import logging
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass, asdict, field
from typing import Dict, Any, Optional, List

API_KEY = "YOUR-API_KEY"

def generate_output_filename() -> str:
    """Generate output filename with current timestamp."""
    from datetime import datetime
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    return f"ulta_com_product_page_scraper_data_{timestamp}.jsonl"

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

@dataclass
class ScrapedData:
    aggregateRating: Dict[str, Any] = field(default_factory=dict)
    availability: str = "out_of_stock"
    brand: str = ""
    category: str = ""
    currency: str = "USD"
    description: str = ""
    features: List[str] = field(default_factory=list)
    images: List[Dict[str, str]] = field(default_factory=list)
    name: str = ""
    preDiscountPrice: Optional[float] = None
    price: float = 0.0
    productId: str = ""
    reviews: List[Dict[str, Any]] = field(default_factory=list)
    seller: Dict[str, Any] = field(default_factory=dict)
    serialNumbers: List[Dict[str, str]] = field(default_factory=list)
    specifications: List[Dict[str, str]] = field(default_factory=list)
    url: str = ""
    videos: List[Dict[str, str]] = field(default_factory=list)

class DataPipeline:
    def __init__(self, jsonl_filename="output.jsonl"):
        self.items_seen = set()
        self.jsonl_filename = jsonl_filename

    def is_duplicate(self, input_data: ScrapedData):
        item_key = input_data.productId or input_data.url
        if item_key in self.items_seen:
            logger.warning(f"Duplicate item found: {item_key}. Skipping.")
            return True
        self.items_seen.add(item_key)
        return False

    def add_data(self, scraped_data: ScrapedData):
        if not self.is_duplicate(scraped_data):
            with open(self.jsonl_filename, mode="a", encoding="UTF-8") as output_file:
                json_line = json.dumps(asdict(scraped_data), ensure_ascii=False)
                output_file.write(json_line + "\n")
            logger.info(f"Saved item to {self.jsonl_filename}")

def detect_currency(price_text: str) -> str:
    price_text = price_text.upper()
    currency_map = {
        "USD": "USD", "US$": "USD", "US $": "USD", "$": "USD",
        "EUR": "EUR", "€": "EUR",
        "GBP": "GBP", "£": "GBP", "GB£": "GBP",
        "JPY": "JPY", "¥": "JPY", "JP¥": "JPY",
        "CAD": "CAD", "CA$": "CAD", "C$": "CAD",
        "AUD": "AUD", "AU$": "AUD", "A$": "AUD",
        "CNY": "CNY", "CN¥": "CNY", "RMB": "CNY",
        "CHF": "CHF", "FR.": "CHF",
        "SEK": "SEK", "KR": "SEK",
        "NZD": "NZD", "NZ$": "NZD",
    }
    for code, currency in currency_map.items():
        if code in price_text:
            return currency
    return "USD"

def parse_price(price_text: str) -> float:
    if not price_text:
        return 0.0
    clean_text = price_text.replace(",", "")
    match = re.search(r'([\d,]+\.?\d*)', clean_text)
    if match:
        try:
            return float(match.group(1))
        except ValueError:
            return 0.0
    return 0.0

def make_absolute_url(url_str: str) -> str:
    if not url_str:
        return ""
    if url_str.startswith(("http://", "https://")):
        return url_str
    if url_str.startswith("//"):
        return "https:" + url_str
    domain = "https://www.ulta.com"
    return urljoin(domain, url_str)

def extract_data(soup: BeautifulSoup) -> Optional[ScrapedData]:
    """Extract structured data from HTML using BeautifulSoup."""
    try:
        json_ld_data = None
        scripts = soup.find_all("script", type="application/ld+json")
        for script in scripts:
            try:
                data = json.loads(script.get_text())
                if isinstance(data, dict) and data.get("@type") == "Product":
                    json_ld_data = data
                    break
            except (json.JSONDecodeError, TypeError):
                continue

        results = ScrapedData()

        # Aggregate Rating
        agg_rating = {"bestRating": 5, "ratingValue": 0.0, "reviewCount": 0, "worstRating": 1}
        if json_ld_data and "aggregateRating" in json_ld_data:
            ar = json_ld_data["aggregateRating"]
            agg_rating["ratingValue"] = float(ar.get("ratingValue", 0))
            agg_rating["reviewCount"] = int(ar.get("reviewCount", 0))

        if agg_rating["ratingValue"] == 0:
            rt_el = soup.select_one(".ReviewStars .Text-ds--body-3")
            if rt_el:
                try:
                    agg_rating["ratingValue"] = float(rt_el.get_text(strip=True))
                except ValueError:
                    pass
            rc_el = soup.select_one(".ReviewStars .pal-c-Link__label")
            if rc_el:
                rc_match = re.search(r'(\d+)', rc_el.get_text())
                if rc_match:
                    agg_rating["reviewCount"] = int(rc_match.group(1))
        results.aggregateRating = agg_rating

        # Availability
        availability = "out_of_stock"
        if json_ld_data and "offers" in json_ld_data:
            offers = json_ld_data["offers"]
            if isinstance(offers, dict):
                avail = offers.get("availability", "").lower()
                if "instock" in avail:
                    availability = "in_stock"
        
        if availability == "out_of_stock":
            stock_text = soup.select_one(".TileDeliveryInfo")
            if stock_text and "in stock" in stock_text.get_text().lower():
                availability = "in_stock"
        results.availability = availability

        # Brand
        brand = ""
        if json_ld_data and "brand" in json_ld_data:
            b = json_ld_data["brand"]
            brand = b if isinstance(b, str) else b.get("name", "")
        
        if not brand:
            brand_el = soup.select_one(".ProductInformation span.pal-c-Link__label") or soup.select_one("h1 span a")
            if brand_el:
                brand = brand_el.get_text(strip=True)
        results.brand = brand

        # Category
        cat_el = soup.select(".Breadcrumbs__List--item")
        if cat_el:
            results.category = cat_el[-1].get_text(strip=True)

        # Currency & Price
        price_container = soup.select_one(".ProductPricing .Price")
        price_text = price_container.get_text() if price_container else ""
        results.currency = detect_currency(price_text)

        # Description
        desc = ""
        if json_ld_data:
            desc = json_ld_data.get("description", "")
        if not desc:
            desc_el = soup.select_one(".ProductSummary p")
            if desc_el:
                desc = desc_el.get_text(strip=True)
        results.description = desc

        # Features
        results.features = [li.get_text(strip=True) for li in soup.select(".ProductDetail .Markdown ul li")]

        # Images
        seen_urls = set()
        images = []
        apollo_script = soup.find("script", id="apollo_state")
        if apollo_script:
            content = apollo_script.get_text().replace("\n", " ")
            mg_regex = r'"moduleName"\s*:\s*"MediaGallery"[^{}]*?"items"\s*:\s*(\[\s*\{.*?\}\s*\])'
            match = re.search(mg_regex, content)
            if match:
                try:
                    items = json.loads(match.group(1))
                    for item in items:
                        img_url = item.get("imageUrl", "")
                        if not img_url or "_vid01" in img_url:
                            continue
                        
                        lower_url = img_url.lower()
                        excluded = ["overlay", "icon", "pattern", "tagline", "logo", "badge", "hp_wk"]
                        if any(x in lower_url for x in excluded):
                            continue
                        
                        base_path = img_url.split("?")[0]
                        full_url = f"{base_path}?w=2000&h=2000&fmt=auto"
                        if full_url not in seen_urls:
                            images.append({"url": full_url, "altText": item.get("altText", "")})
                            seen_urls.add(full_url)
                except json.JSONDecodeError:
                    pass

        if not images:
            for img in soup.select(".ProductHero__MediaGallery .swiper-slide img"):
                src = img.get("src", "")
                alt = img.get("alt", "")
                if not src or "_vid01" in src:
                    continue
                
                lower_src = src.lower()
                excluded = ["overlay", "icon", "pattern", "tagline", "logo", "badge", "hp_wk"]
                if any(x in lower_src for x in excluded):
                    continue
                
                base_path = src.split("?")[0]
                full_url = f"{base_path}?w=2000&h=2000&fmt=auto"
                if full_url not in seen_urls:
                    images.append({"url": full_url, "altText": alt})
                    seen_urls.add(full_url)
        results.images = images

        # Name
        name = ""
        h1 = soup.select_one(".ProductInformation h1")
        if h1:
            import copy
            h1_copy = copy.copy(h1)
            for tag in h1_copy.select("a, span.pal-c-Link__label"):
                tag.decompose()
            name = h1_copy.get_text(strip=True)
        
        if not name:
            name_el = soup.select_one("h1 span.Text-ds--title-5")
            if name_el:
                name = name_el.get_text(strip=True)
        
        if not name and json_ld_data:
            name = json_ld_data.get("name", "").strip()

        if not name:
            meta_title = soup.find("meta", property="og:title")
            title_text = meta_title["content"] if meta_title else soup.title.string if soup.title else ""
            if " - " in title_text:
                parts = title_text.split(" - ")
                if len(parts) > 1:
                    name = parts[1].split(" |")[0]

        # Cleaning Suffixes
        name = name.strip()
        re_size = re.compile(r'\s*-\s*\d+(?:\.\d+)?\s*(?:oz|ml|g|fl\.?\s?oz|ct|count|pc|pcs|lb|kg|units?)\s*$', re.IGNORECASE)
        name = re_size.sub("", name)
        if " - " in name:
            parts = name.split(" - ")
            if len(parts) > 1:
                last_part = parts[-1].strip()
                if re.match(r'^\d', last_part):
                    name = " - ".join(parts[:-1]).strip()
        results.name = name

        # Prices
        old_price_el = soup.select_one(".ProductPricing .pal-c-Text__decoration--line-through")
        if old_price_el:
            results.preDiscountPrice = parse_price(old_price_el.get_text())

        price_val = 0.0
        if json_ld_data and "offers" in json_ld_data:
            offers = json_ld_data["offers"]
            p_val = offers.get("price")
            if isinstance(p_val, (int, float)):
                price_val = float(p_val)
            elif isinstance(p_val, str):
                price_val = parse_price(p_val)
        
        if price_val == 0:
            price_span = soup.select_one(".ProductPricing .Price span")
            if price_span:
                price_val = parse_price(price_span.get_text())
        results.price = price_val

        # Product ID
        product_id = json_ld_data.get("productID", "") if json_ld_data else ""
        if not product_id:
            canon = soup.find("link", rel="canonical")
            if canon and canon.get("href"):
                pid_match = re.search(r'pimprod\d+', canon["href"])
                if pid_match:
                    product_id = pid_match.group(0)
        results.productId = product_id

        # Reviews
        reviews_list = []
        if json_ld_data and "review" in json_ld_data:
            rev_entries = json_ld_data["review"]
            if isinstance(rev_entries, dict): rev_entries = [rev_entries]
            for r in rev_entries:
                author = r.get("author", {}).get("name", "") if isinstance(r.get("author"), dict) else ""
                reviews_list.append({
                    "author": author,
                    "content": r.get("reviewBody", ""),
                    "date": r.get("datePublished", ""),
                    "rating": float(r.get("reviewRating", {}).get("ratingValue", 0)) if isinstance(r.get("reviewRating"), dict) else 0.0,
                    "title": r.get("name", "")
                })
        results.reviews = reviews_list

        # Seller
        results.seller = {"name": "Ulta Beauty", "rating": None, "url": "https://www.ulta.com/"}

        # SKU
        sku = json_ld_data.get("sku", "") if json_ld_data else ""
        if not sku:
            sku_text = soup.select_one(".Markdown--body-2 p")
            if sku_text:
                sku_match = re.search(r'Item\s+(\d+)', sku_text.get_text())
                if sku_match:
                    sku = sku_match.group(1)
        if sku:
            results.serialNumbers = [{"type": "SKU", "value": sku}]

        # Specifications
        specs = []
        size_key_el = soup.select_one(".ProductDimension .Text-ds--neutral-600")
        size_val_el = soup.select_one(".ProductDimension .Text-ds--black")
        if size_val_el:
            specs.append({
                "key": size_key_el.get_text(strip=True).strip(" :") if size_key_el else "Size",
                "value": size_val_el.get_text(strip=True)
            })

        for acc in soup.select(".pal-c-Accordion"):
            title_el = acc.find("h3")
            if not title_el: continue
            title = title_el.get_text(strip=True)

            if title == "Details":
                for h4 in acc.find_all("h4"):
                    if h4.get_text(strip=True) == "Key Ingredients":
                        ingredients = []
                        sibling = h4.find_next_sibling()
                        while sibling:
                            if sibling.name == "ul":
                                for li in sibling.find_all("li"):
                                    t = li.get_text(strip=True)
                                    ingredients.append(t.split(":")[0].strip() if ":" in t else t)
                                break
                            if sibling.name in ["h4", "h3"]: break
                            sibling = sibling.find_next_sibling()
                        if ingredients:
                            specs.append({"key": "Key Ingredients", "value": ", ".join(ingredients)})

            elif title == "How To Use":
                parts = []
                for p in acc.select(".Markdown p"):
                    txt = p.get_text(strip=True)
                    if txt.startswith("Precautions:"): break
                    if txt: parts.append(txt)
                if parts:
                    specs.append({"key": "How To Use", "value": " ".join(parts)})
            
            elif title == "Ingredients":
                p_ing = acc.select_one(".Markdown p")
                if p_ing:
                    specs.append({"key": "Ingredients", "value": p_ing.get_text(strip=True)})
            
            elif title == "Key Ingredients":
                ingredients = []
                for li in acc.select("ul li"):
                    t = li.get_text(strip=True)
                    ingredients.append(t.split(":")[0].strip() if ":" in t else t)
                if ingredients:
                    specs.append({"key": "Key Ingredients", "value": ", ".join(ingredients)})
        
        results.specifications = specs

        # URL
        final_url = json_ld_data.get("url", "") if json_ld_data else ""
        if not final_url:
            canon = soup.select_one("link[data-rh='true'][rel='canonical']")
            if canon: final_url = canon.get("href", "")
        results.url = make_absolute_url(final_url)

        # Videos
        results.videos = [{"url": make_absolute_url(img.get("src"))} 
                          for img in soup.select(".swiper-slide img") 
                          if img.get("src") and "vid01" in img.get("src")]

        return results
    except Exception as e:
        logger.error(f"Error extracting data: {e}")
        return None

def scrape_page(url: str, pipeline: DataPipeline, retries: int = 3) -> None:
    """Scrape a single page with retry logic."""
    payload = {
        "api_key": API_KEY,
        "url": url,
        "optimize_request": True,
    }

    tries = 0
    success = False

    while tries <= retries and not success:
        try:
            proxy_url = 'https://proxy.scrapeops.io/v1/?' + urlencode(payload)
            response = requests.get(proxy_url, timeout=30)

            if response.status_code == 200:
                soup = BeautifulSoup(response.text, "lxml")
                scraped_data = extract_data(soup)
                
                if scraped_data:
                    pipeline.add_data(scraped_data)
                    success = True
                else:
                    logger.warning(f"No data extracted from {url}")
            else:
                logger.warning(f"Request failed for {url} with status {response.status_code}")
        except Exception as e:
            logger.error(f"Exception scraping {url}: {e}")
        finally:
            tries += 1

    if not success:
        logger.error(f"Failed to scrape {url} after {retries} retries.")

def concurrent_scraping(urls: List[str], max_threads: int = 1, max_retries: int = 3, output_file: str = None) -> None:
    """Scrape multiple URLs concurrently."""
    if output_file is None:
        output_file = generate_output_filename()
    pipeline = DataPipeline(jsonl_filename=output_file)
    with ThreadPoolExecutor(max_workers=max_threads) as executor:
        futures = [executor.submit(scrape_page, url, pipeline, max_retries) for url in urls]
        for future in futures:
            future.result()

if __name__ == "__main__":
    urls = [
        "https://www.ulta.com/p/lightweight-scalp-serum-thinning-hair-pimprod2053188",
    ]

    logger.info("Starting concurrent scraping...")
    concurrent_scraping(urls, max_threads=1, max_retries=3)
    logger.info("Scraping complete.")