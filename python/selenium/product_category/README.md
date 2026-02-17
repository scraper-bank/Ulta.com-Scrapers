# Ulta Product Category Scraper - Selenium (Python)

This powerful Python scraper is designed to extract comprehensive product listing data from Ulta category pages using Selenium and Selenium-Wire. It leverages advanced browser automation and ScrapeOps residential proxies to navigate Ulta's dynamic content, capturing detailed product information, pagination details, and category metadata with high reliability.

## Table of Contents

- [What This Scraper Extracts](#what-this-scraper-extracts)
- [Quick Start](#quick-start)
- [Supported URLs](#supported-urls)
- [Configuration](#configuration)
- [Output Schema](#output-schema)
- [Anti-Bot Protection](#anti-bot-protection)
- [How It Works](#how-it-works)
- [Error Handling & Troubleshooting](#error-handling--troubleshooting)
- [Alternative Implementations](#alternative-implementations)

## What This Scraper Extracts

- **appliedFilters (array)**: List of currently active filters on the category page.
- **bannerImage (string)**: URL of the hero or header image for the category.
- **breadcrumbs (array)**: Navigation path leading to the current category.
- **categoryId (string)**: The unique identifier for the category (e.g., "skin-care").
- **categoryName (string)**: The display name of the category.
- **categoryUrl (string)**: The full URL of the category being scraped.
- **description (string)**: The SEO description or promotional text found on the category page.
- **pagination (object)**: Includes current page, total pages, results per page, and total result count.
- **products (array)**: List of product objects containing IDs, names, brands, prices (current and pre-discount), ratings, review counts, and availability status.
- **subcategories (array)**: List of related sub-navigation links and names.

## Quick Start

### Prerequisites

- Python 3.7 or higher
- pip package manager (for Python) or npm (for Node.js)

### Installation

1. Install required dependencies:

```bash
pip install selenium beautifulsoup4 selenium-wire undetected-chromedriver
```

2. Get your ScrapeOps API key from [https://scrapeops.io/app/register/ai-scraper](https://scrapeops.io/app/register/ai-scraper)

3. Update the API key in the scraper:

```python
API_KEY = "YOUR-API-KEY"
```

### Running the Scraper

1. Navigate to the scraper directory:

```bash
cd python/selenium/product_category
```

2. Edit the URLs in `scraper/ulta_scraper_product_category_v1.py`:

```python
# In ulta_scraper_product_category_v1.py
url = "https://www.ulta.com/shop/skin-care"
```

3. Run the scraper:

```bash
python ulta_scraper_product_category_v1.py
```

The scraper will generate a timestamped JSONL file (e.g., `Ulta_com_product_category_page_scraper_data_20260114_120000.jsonl`) containing all extracted data.

### Example Output

See `example-data/product_category.json` for a sample of the extracted data structure.

## Supported URLs

The scraper supports the following URL patterns:

- `https://www.ulta.com/shop/[category-name]`
- `https://www.ulta.com/shop/skin-care`
- `https://www.ulta.com/shop/makeup`
- `https://www.ulta.com/shop/hair`

## Configuration

### Scraper Parameters

The scraper supports several configuration options. See the scraper code for available parameters.

### ScrapeOps Configuration

The scraper can use ScrapeOps for anti-bot protection and request optimization:

```python
# ScrapeOps proxy configuration
proxy_url = f"https://proxy.scrapeops.io/v1/?api_key={API_KEY}"
```

**ScrapeOps Features:**
- Proxy rotation (may help reduce IP blocking)
- Request header optimization (can help reduce detection)
- Rate limiting management
- Note: CAPTCHA challenges may occur depending on site behavior and cannot be guaranteed to be resolved automatically

## Output Schema

The scraper outputs data in JSONL format (one JSON object per line). Each object contains:

| Field | Type | Description |
| :--- | :--- | :--- |
| `appliedFilters` | array | Array |
| `bannerImage` | string | String value |
| `breadcrumbs` | array | Array of objects |
| `categoryId` | string | String value |
| `categoryName` | string | String value |
| `categoryUrl` | string | String value |
| `description` | string | String value |
| `pagination` | object | Object containing nested fields |
| `products` | array | Array of objects |
| `subcategories` | array | Array of objects |

### Field Descriptions

- **appliedFilters** (array): Contains a list of items
- **bannerImage** (string): https://media.ulta.com/i/ulta/skin-care-hero?w=720&fmt=webp
- **breadcrumbs** (array): Contains a list of object items
- **categoryId** (string): skin-care
- **categoryName** (string): Skin Care
- **categoryUrl** (string): https://www.ulta.com/shop/skin-care
- **description** (string): Text content (truncated)
- **pagination** (object): Contains nested data
- **products** (array): Contains a list of object items
- **subcategories** (array): Contains a list of object items

### Field Details
- **pagination**: Includes `currentPage`, `totalPages`, `totalResults`, and `nextPageUrl`.
- **products**: Each object in the array includes `productId`, `brand`, `name`, `price`, `rating`, and `url`.

## Anti-Bot Protection

This scraper can integrate with ScrapeOps to help handle Ulta's anti-bot measures:

### Why ScrapeOps?

Ulta may employ various anti-scraping measures including:
- Rate limiting and IP blocking
- Browser fingerprinting
- CAPTCHA challenges (may occur depending on site behavior)
- JavaScript rendering requirements
- Request pattern analysis

### ScrapeOps Integration

The scraper can use ScrapeOps proxy service which may provide:

1. **Proxy Rotation**: May help distribute requests across multiple IP addresses
2. **Request Optimization**: May optimize headers and request patterns to reduce detection
3. **Retry Logic**: Built-in retry mechanism with exponential backoff

**Note**: Anti-bot measures vary by site and may change over time. CAPTCHA challenges may occur and cannot be guaranteed to be resolved automatically. Using proxies and browser automation can help reduce blocking, but effectiveness depends on the target site's specific anti-bot measures.

### Getting Started with ScrapeOps

1. Sign up for a free account at [https://scrapeops.io/app/register/ai-scraper](https://scrapeops.io/app/register/ai-scraper)
2. Get your API key from the dashboard
3. Replace `YOUR-API-KEY` in the scraper code
4. The scraper can use ScrapeOps for requests (if configured)

**Free Tier**: ScrapeOps offers a generous free tier perfect for testing and small-scale scraping.

## How It Works

The scraper uses **Selenium** combined with **undetected-chromedriver** to mimic a real human user. It initializes a browser instance that navigates to the specified Ulta category URL. Because Ulta relies heavily on JavaScript to load its product grid, Selenium waits for specific elements (like product cards) to appear in the DOM using `WebDriverWait`.

The script utilizes a `DataPipeline` to manage the extracted information, ensuring duplicates are filtered out before saving. It maps the HTML elements to structured Python `dataclasses` (`Product`, `Pagination`, `ScrapedData`), which provides strict typing and easy conversion to JSON. The integration of `selenium-wire` allows the scraper to route traffic through ScrapeOps residential proxies, masking the scraper's identity and rotating IP addresses to avoid detection.

## Error Handling & Troubleshooting

- **TimeoutException**: Occurs if the page takes too long to load or selectors aren't found. Check if your internet connection is stable or if Ulta has changed its HTML structure.
- **StaleElementReferenceException**: This happens if the DOM updates while the scraper is trying to read an element. The script includes basic retry logic to handle these cases.
- **Proxy Issues**: If you receive 403 or 401 errors, verify that your ScrapeOps API key is correct and that you have remaining credits.

### Debugging

Enable detailed logging:

```python
# Enable debug logging
import logging
logging.basicConfig(level=logging.DEBUG)
```

This will show:
- Request URLs and responses
- Extraction steps
- Parsing errors
- Retry attempts

### Retry Logic

The scraper includes retry logic with configurable retry attempts and exponential backoff.

## Alternative Implementations

This repository provides multiple implementations for scraping Ulta Product Category pages:

### Python Implementations

- [BeautifulSoup - Product Category](./python/BeautifulSoup/product_category/README.md)
- [Playwright - Product Category](./python/playwright/product_category/README.md)

### Node.js Implementations

- [Cheerio - Product Category](./node/cheerio-axios/product_category/README.md)
- [Playwright - Product Category](./node/playwright/product_category/README.md)
- [Puppeteer - Product Category](./node/puppeteer/product_category/README.md)

### Choosing the Right Implementation

**Use BeautifulSoup/Cheerio** when:
- You need fast, lightweight scraping
- JavaScript rendering is not required
- You want minimal dependencies
- You're scraping simple HTML pages

**Use Playwright** when:
- You need modern browser automation with excellent API
- You want built-in waiting and auto-waiting features
- You need cross-browser support (Chromium, Firefox, WebKit)
- You want reliable network interception

**Use Puppeteer** when:
- You only need Chromium/Chrome support
- You want a mature, stable API
- You need Chrome DevTools Protocol features
- You prefer a smaller dependency footprint

**Use Selenium** when:
- You need maximum browser compatibility
- You're working with legacy systems
- You need WebDriver standard compliance
- You want the most widely-used framework


## Performance Considerations

### Concurrency

The scraper supports concurrent requests. See the scraper code for configuration options.

**Recommendations:**
- Start with minimal concurrency for testing
- Gradually increase based on your ScrapeOps plan limits
- Monitor for rate limiting or blocking

### Output Format

Data is saved in JSONL format (one JSON object per line):
- Efficient for large datasets
- Easy to process line-by-line
- Can be imported into databases or data processing tools
- Each line is a complete, valid JSON object

### Memory Usage

The scraper processes data incrementally:
- Products are written to file immediately after extraction
- No need to load entire dataset into memory
- Suitable for scraping large pages

## Best Practices

1. **Respect Rate Limits**: Use appropriate delays and concurrency settings
2. **Monitor ScrapeOps Usage**: Track your API usage in the ScrapeOps dashboard
3. **Handle Errors Gracefully**: Implement proper error handling and logging
4. **Validate URLs**: Ensure URLs are valid Ulta pages before scraping
5. **Update Selectors**: Ulta may change HTML structure; update selectors as needed
6. **Test Regularly**: Test scrapers regularly to catch breaking changes early

## Support & Resources

- **ScrapeOps Documentation**: [https://scrapeops.io/docs/intro/](https://scrapeops.io/docs/intro/)
- **Framework Documentation**: See framework-specific documentation
- **Example Output**: See `example-data/product_category.json` for sample data structure
- **Scraper Code**: See `scraper/ulta_scraper_product_category_v1.py` for implementation details

## License

This scraper is provided as-is for educational and commercial use. Please ensure compliance with Ulta's Terms of Service and robots.txt when using this scraper.