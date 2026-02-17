# Ulta Product Search Scraper - Puppeteer (Node.js)

This high-performance Node.js scraper allows you to extract comprehensive product listing data from Ulta search results using Puppeteer and ScrapeOps. It is designed to handle dynamic content, bypass anti-bot detections with stealth plugins, and provide structured JSON data for market research or price monitoring.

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
- **Pagination Details**: Current page, total pages, and URLs for next/previous result pages.
- **Product Information**: 
    - Basic details: Name, Brand, Product ID, and URL.
    - Pricing: Current price, pre-discount price, and price ranges for variants.
    - Ratings: Aggregate rating value and total review count.
    - Media: Primary image URLs and additional product images.
    - Availability: Stock status and shipping messages.
- **Search Metadata**: Contextual information about the search query.
- **Related Content**: Sponsored products and related search terms.

## Quick Start

### Prerequisites

- Node.js 14 or higher
- pip package manager (for Python) or npm (for Node.js)

### Installation

1. Install required dependencies:

```bash
npm install puppeteer cheerio
```

2. Get your ScrapeOps API key from [https://scrapeops.io/app/register/ai-scraper](https://scrapeops.io/app/register/ai-scraper)

3. Update the API key in the scraper:

```javascript
const API_KEY = "YOUR-API-KEY";
```

### Running the Scraper

1. Navigate to the scraper directory:

```bash
cd node/puppeteer/product_search
```

2. Edit the URLs in `scraper/ulta_scraper_product_search_v1.js`:

```javascript
// In ulta_scraper_product_search_v1.js
const url = "https://www.ulta.com/search?search=hair+shampoo";
```

3. Run the scraper:

```bash
node ulta_scraper_product_search_v1.js
```

The scraper will generate a timestamped JSONL file (e.g., `Ulta_com_product_search_page_scraper_data_20260114_120000.jsonl`) containing all extracted data.

### Example Output

See `example-data/product_search.json` for a sample of the extracted data structure.

## Supported URLs

The scraper supports the following URL patterns:

- `https://www.ulta.com`
- `https://www.ulta.com/search`
- `https://www.ulta.com/search?search=`
- `https://www.ulta.com/search?search=hair+shampoo`

## Configuration

### Scraper Parameters

The scraper supports several configuration options. See the scraper code for available parameters.

### ScrapeOps Configuration

The scraper can use ScrapeOps for anti-bot protection and request optimization:

```javascript
// ScrapeOps proxy configuration
const proxyUrl = `https://proxy.scrapeops.io/v1/?api_key=${API_KEY}`;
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
| `breadcrumbs` | null | null value |
| `pagination` | object | Object containing nested fields |
| `products` | array | Array of objects |
| `recommendations` | null | null value |
| `relatedSearches` | array | Array of objects |
| `searchMetadata` | object | Object containing nested fields |
| `sponsoredProducts` | array | Array |

### Field Descriptions

- **breadcrumbs** (null): Currently returns null for search pages as navigation is query-based.
- **pagination** (object): Contains nested data including `currentPage`, `hasNextPage`, and the URL for the next set of results.
- **products** (array): Contains a list of object items, each representing a product with fields like `brand`, `name`, `price`, and `images`.
- **recommendations** (null): Placeholder for recommended items if present on the page.
- **relatedSearches** (array): Contains a list of strings or objects representing terms related to the current query.
- **searchMetadata** (object): Contains nested data regarding the search execution, such as total results found.
- **sponsoredProducts** (array): Contains a list of items that are marked as sponsored in the search results.

### Field Details
The `products` array contains objects with a `priceRange` field (including `minPrice` and `maxPrice`) and an `aggregateRating` object (including `ratingValue` and `reviewCount`).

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

This scraper uses **Puppeteer** with the **Stealth Plugin** to launch a headless browser instance that mimics real user behavior. It navigates to the specified Ulta search URL and waits for the content to load. Once the page is ready, it passes the HTML to **Cheerio** for fast and efficient parsing of structured data. The script includes a `DataPipeline` class that handles deduplication and streams the results into a `.jsonl` file to ensure low memory consumption even when processing large result sets.

## Error Handling & Troubleshooting

- **Timeout Errors**: Ulta pages can be heavy. Increase the `timeout` value in the `CONFIG` object if pages fail to load.
- **Empty Results**: This often indicates a selector change or a bot challenge. Ensure your ScrapeOps API key is active and check if the site layout has updated.
- **Rate Limiting**: If you receive 403 or 429 errors, reduce the `maxConcurrency` or ensure you are using ScrapeOps residential proxies.

### Debugging

Enable detailed logging:

```javascript
// Enable debug logging
console.log('Debug mode enabled');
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
- [Selenium - Product Search](./python/selenium/product_search/README.md)

### Node.js Implementations

- [Cheerio - Product Search](./node/cheerio-axios/product_search/README.md)
- [Playwright - Product Search](./node/playwright/product_search/README.md)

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
- **Scraper Code**: See `scraper/ulta_scraper_product_search_v1.js` for implementation details

## License

This scraper is provided as-is for educational and commercial use. Please ensure compliance with Ulta's Terms of Service and robots.txt when using this scraper.