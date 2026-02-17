# Ulta Product Category Scraper - Playwright (Python)

This powerful Ulta scraper allows you to efficiently extract comprehensive product listing data from Ulta category pages. Built with Python and Playwright, it handles dynamic content and complex page structures to gather product details, pricing, and availability while utilizing ScrapeOps for robust anti-bot bypass.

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
- **bannerImage (string)**: URL of the category's hero or banner image.
- **breadcrumbs (array)**: Navigation path leading to the current category.
- **categoryId (null)**: Unique identifier for the category (if available).
- **categoryName (string)**: The name of the category (e.g., "Skin Care").
- **categoryUrl (string)**: The direct URL to the category page.
- **description (string)**: The SEO or marketing description of the category.
- **pagination (object)**: Details including current page, total pages, and total results.
- **products (array)**: List of product objects containing:
    - Product Name (string)
    - Brand (string)
    - Price (number)
    - Product ID (string)
    - Rating (number)
    - Review Count (number)
    - Availability status (string)
    - Image URL (string)
- **subcategories (array)**: List of related sub-categories found on the page.

## Quick Start

### Prerequisites

- Python 3.7 or higher
- pip package manager (for Python) or npm (for Node.js)

### Installation

1. Install required dependencies:

```bash
pip install playwright beautifulsoup4
```

2. Get your ScrapeOps API key from [https://scrapeops.io/app/register/ai-scraper](https://scrapeops.io/app/register/ai-scraper)

3. Update the API key in the scraper:

```python
API_KEY = "YOUR-API-KEY"
```

### Running the Scraper

1. Navigate to the scraper directory:

```bash
cd python/playwright/product_category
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
| `categoryId` | null | null value |
| `categoryName` | string | String value |
| `categoryUrl` | string | String value |
| `description` | string | String value |
| `pagination` | object | Object containing nested fields |
| `products` | array | Array of objects |
| `subcategories` | array | Array of objects |

### Field Descriptions

- **appliedFilters** (array): Contains a list of items currently filtering the view.
- **bannerImage** (string): The URL of the main visual header for the category.
- **breadcrumbs** (array): Contains a list of object items representing the site hierarchy.
- **categoryId** (null): Internal unique identifier for the category.
- **categoryName** (string): The human-readable name of the category.
- **categoryUrl** (string): The canonical URL for the category.
- **description** (string): The descriptive text found at the top or bottom of the page.
- **pagination** (object): Contains nested data regarding results count and page navigation.
- **products** (array): Contains a list of object items representing individual products.
- **subcategories** (array): Contains a list of object items for related sub-navigation.

### Field Details

The `products` array contains objects with fields such as `productId`, `name`, `brand`, `price`, `rating`, and `reviewCount`. The `pagination` object includes `totalResults` (integer) and `totalPages` (integer) to help manage large category crawls.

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

This scraper uses **Playwright** to launch a headless browser and navigate to the specified Ulta category URL.
- **Navigation**: It utilizes `async_playwright` to load the page and waits for network idle states to ensure all product cards are rendered.
- **Extraction**: It uses a combination of CSS selectors and internal data structures to extract product details. It includes a helper function to convert relative URLs to absolute URLs.
- **Processing**: Data is structured into a `ScrapedData` dataclass. A `DataPipeline` class handles deduplication by hashing product content to ensure the same page isn't processed twice.
- **Persistence**: Extracted items are appended line-by-line to a JSONL file, ensuring data safety even if the process is interrupted.

## Error Handling & Troubleshooting

If the scraper fails to find products, ensure that the selectors haven't changed. Ulta frequently updates their frontend. If you encounter 403 Forbidden errors, check that your ScrapeOps API key is valid and that the residential proxy configuration is active.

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
- [Selenium - Product Category](./python/selenium/product_category/README.md)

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