# Ulta Product Search Scraper - Playwright (Python)

This powerful Python-based scraper is designed to extract comprehensive search results from Ulta Beauty using the Playwright framework. It efficiently captures product details, pricing, ratings, and pagination data, utilizing ScrapeOps residential proxies to navigate anti-bot protections seamlessly.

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

- **breadcrumbs (array)**: Navigation path for the current search context.
- **pagination (object)**: Details including current page, total pages, and next/previous page URLs.
- **products (array)**: Comprehensive list of products including Name, Brand, Price, Product ID, and Ratings.
- **recommendations (object)**: Suggested products or categories based on the search.
- **relatedSearches (array)**: List of search terms related to the current query.
- **searchMetadata (object)**: Technical metadata regarding the search execution and results count.
- **sponsoredProducts (array)**: List of products explicitly marked as sponsored in search results.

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
cd python/playwright/product_search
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
- `https://www.ulta.com/search?search=hair+shampoo`
- General Ulta search result pages with pagination parameters.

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
| `breadcrumbs` | array | Array of navigation links |
| `pagination` | object | Object containing nested fields like `currentPage` and `hasNextPage` |
| `products` | array | Array of objects representing individual product details |
| `recommendations` | object | Object containing nested product recommendation data |
| `relatedSearches` | array | Array of strings for related search queries |
| `searchMetadata` | object | Object containing search-specific metadata |
| `sponsoredProducts` | array | Array of products that are promoted/sponsored |

### Field Descriptions

- **breadcrumbs** (array): Contains a list of items showing the category path.
- **pagination** (object): Contains nested data such as `totalPages` and `nextPageUrl`.
- **products** (array): Contains a list of object items including `name`, `brand`, `price`, and `url`.
- **recommendations** (object): Contains nested data about suggested items.
- **relatedSearches** (array): Contains a list of items for alternative search terms.
- **searchMetadata** (object): Contains nested data regarding the search query and result count.
- **sponsoredProducts** (array): Contains a list of items marked as "Sponsored" on the page.

### Field Details
The `products` array contains detailed objects with `aggregateRating` (nested ratings), `priceRange` (min/max prices), and `images` (array of image URLs).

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

The scraper uses **Playwright** to launch a headless browser and navigate to Ulta's search pages. It utilizes `stealth_async` to minimize detection by anti-bot systems. Once the page loads, the scraper extracts data using a combination of CSS selectors and JSON-LD parsing (if available). The `DataPipeline` class handles de-duplication and saves the results incrementally to a JSONL file. Currency detection and price cleaning are handled via utility functions to ensure data consistency.

## Error Handling & Troubleshooting

- **Timeout Errors**: Occur if the page fails to load. Increase the timeout in the Playwright `goto` settings.
- **Proxy Issues**: Ensure your ScrapeOps API key is valid and you have remaining credits.
- **Selector Changes**: If Ulta updates their website layout, selectors in the code may need updating.
- **Rate Limiting**: If you encounter 403 or 429 errors, increase the delay between requests or reduce concurrency.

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
- [Selenium - Product Search](./python/selenium/product_search/README.md)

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
- **Example Output**: See `example-data/product_search.json` for sample data structure
- **Scraper Code**: See `scraper/ulta_scraper_product_search_v1.py` for implementation details

## License

This scraper is provided as-is for educational and commercial use. Please ensure compliance with Ulta's Terms of Service and robots.txt when using this scraper.