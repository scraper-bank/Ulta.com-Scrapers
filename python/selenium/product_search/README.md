# Ulta Product Search Scraper - Selenium (Python)

This powerful Selenium-based Python scraper is designed to extract comprehensive product listing data from Ulta search result pages. It utilizes advanced browser automation and ScrapeOps residential proxies to navigate through search results, capturing detailed product information, pricing, ratings, and pagination metadata while bypassing sophisticated anti-bot protections.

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

- **Breadcrumbs**: Navigation path for the current search context.
- **Pagination Details**: Current page, total pages, and URLs for next/previous pages.
- **Product Information**: 
    - Product Name (string)
    - Product ID (string)
    - Brand (string)
    - Description (string)
    - Product URL (string)
- **Pricing Data**: 
    - Current Price (number)
    - Pre-discount Price (number)
    - Price Range (min/max prices for variants)
    - Currency (string)
- **Ratings & Reviews**: Aggregate rating value, review count, and rating scales.
- **Media**: Product image URLs (array) and video links.
- **Status & Metadata**: Availability status (e.g., "in_stock"), sponsored tags, badges, and search metadata.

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
cd python/selenium/product_search
```

2. Edit the URLs in `scraper/ulta_scraper_product_search_v1.py`:

```python
# In ulta_scraper_product_search_v1.py
url = "https://www.ulta.com/search?search=hair+shampoo"
```

3. Run the scraper:

```bash
python ulta_scraper_product_search_v1.py
```

The scraper will generate a timestamped JSONL file (e.g., `Ulta_com_product_search_page_scraper_data_20260114_120000.jsonl`) containing all extracted data.

### Example Output

See `example-data/product_search.json` for a sample of the extracted data structure.

## Supported URLs

The scraper supports the following URL patterns:

- `https://www.ulta.com/search?search={query}`
- `https://www.ulta.com/search?search={query}&page={page_number}`
- `https://www.ulta.com` (General search landing pages)

Examples:
- `https://www.ulta.com/search?search=hair+shampoo`
- `https://www.ulta.com/search?search=moisturizer&page=2`

## Configuration

### Scraper Parameters

The scraper supports several configuration options. See the scraper code for available parameters.

### ScrapeOps Configuration

The scraper can use ScrapeOps for anti-bot protection and request optimization:

```python
# ScrapeOps proxy configuration
PROXY_CONFIG = {
    'proxy': {
        'http': f'http://scrapeops:{API_KEY}@residential-proxy.scrapeops.io:8181',
        'https': f'http://scrapeops:{API_KEY}@residential-proxy.scrapeops.io:8181',
        'no_proxy': 'localhost:127.0.0.1'
    }
}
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
| `breadcrumbs` | null | Navigation hierarchy (if available) |
| `pagination` | object | Object containing nested fields like `currentPage` and `hasNextPage` |
| `products` | array | Array of objects containing detailed product data |
| `recommendations` | null | Suggested items based on search |
| `relatedSearches` | array | List of related search terms |
| `searchMetadata` | object | Meta information about the search query and results count |
| `sponsoredProducts` | null | List of promoted items |

### Field Descriptions

- **breadcrumbs** (null): Path indicating the user's location within the site hierarchy.
- **pagination** (object): Contains `currentPage` (int), `hasNextPage` (bool), and `nextPageUrl` (string) to facilitate crawling.
- **products** (array): The core data list. Each item includes `productId`, `brand`, `name`, `price`, and `aggregateRating`.
- **recommendations** (null): Items suggested by the Ulta engine.
- **relatedSearches** (array): Strings representing similar search queries.
- **searchMetadata** (object): Includes internal tracking IDs and result statistics.
- **sponsoredProducts** (null): Products that are paid advertisements in the search results.

**Field Details:**
The `products` array contains nested `aggregateRating` objects (with `ratingValue` and `reviewCount`) and `priceRange` objects (with `minPrice` and `maxPrice`) to handle products with multiple sizes or variants.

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

This scraper uses **Selenium** with `undetected_chromedriver` to simulate a real user session on Ulta.com. 

1. **Initialization**: It sets up a thread-local WebDriver instance configured with ScrapeOps residential proxies.
2. **Navigation**: The scraper loads the search URL and uses `WebDriverWait` to ensure the dynamic product grid is fully rendered.
3. **Data Extraction**: It uses a combination of Selenium selectors and BeautifulSoup to parse the page source. It specifically looks for JSON-LD scripts or internal data objects often found in Ulta's frontend to extract clean, structured data.
4. **Pagination**: The scraper identifies the "Next" button or page links to iterate through multiple result pages.
5. **Processing**: Extracted data is passed through a `DataPipeline` that checks for duplicate `productId`s before appending the results to a `.jsonl` file.

## Error Handling & Troubleshooting

### Troubleshooting

- **Timeout Errors**: If the page loads slowly, increase the `WebDriverWait` timeout in the code.
- **Blocked Requests**: If you encounter 403 errors, ensure your ScrapeOps API key is active and you are using the residential proxy endpoint.
- **Stale Elements**: The scraper handles `StaleElementReferenceException` by re-finding elements before interaction.
- **Dynamic Content**: If product details are missing, Ulta may have changed their class names; check the selectors in the extraction logic.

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

This repository provides multiple implementations for scraping Ulta Product Search pages:

### Python Implementations

- [BeautifulSoup - Product Search](./python/BeautifulSoup/product_search/README.md)
- [Playwright - Product Search](./python/playwright/product_search/README.md)

### Node.js Implementations

- [Cheerio - Product Search](./node/cheerio-axios/product_search/README.md)
- [Playwright - Product Search](./node/playwright/product_search/README.md)
- [Puppeteer - Product Search](./node/puppeteer/product_search/README.md)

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

The scraper supports concurrent requests using `ThreadPoolExecutor`.

**Recommendations:**
- Start with minimal concurrency (e.g., 2-3 threads) for testing.
- Gradually increase based on your ScrapeOps plan limits.
- Monitor for rate limiting or blocking.

### Output Format

Data is saved in JSONL format (one JSON object per line):
- Efficient for large datasets.
- Easy to process line-by-line.
- Can be imported into databases or data processing tools.
- Each line is a complete, valid JSON object.

### Memory Usage

The scraper processes data incrementally:
- Products are written to file immediately after extraction.
- No need to load entire dataset into memory.
- Suitable for scraping large pages.

## Best Practices

1. **Respect Rate Limits**: Use appropriate delays and concurrency settings.
2. **Monitor ScrapeOps Usage**: Track your API usage in the ScrapeOps dashboard.
3. **Handle Errors Gracefully**: Implement proper error handling and logging.
4. **Validate URLs**: Ensure URLs are valid Ulta pages before scraping.
5. **Update Selectors**: Ulta may change HTML structure; update selectors as needed.
6. **Test Regularly**: Test scrapers regularly to catch breaking changes early.

## Support & Resources

- **ScrapeOps Documentation**: [https://scrapeops.io/docs/intro/](https://scrapeops.io/docs/intro/)
- **Framework Documentation**: [Selenium Python Docs](https://selenium-python.readthedocs.io/)
- **Example Output**: See `example-data/product_search.json` for sample data structure
- **Scraper Code**: See `scraper/ulta_scraper_product_search_v1.py` for implementation details

## License

This scraper is provided as-is for educational and commercial use. Please ensure compliance with Ulta's Terms of Service and robots.txt when using this scraper.