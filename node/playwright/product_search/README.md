# Ulta Product Search Scraper - Playwright (Node.js)

Efficiently extract product search results from Ulta using Node.js and Playwright. This scraper is designed to navigate search result pages, handle dynamic content, and capture comprehensive product metadata including pricing, ratings, and availability while utilizing ScrapeOps for enhanced reliability.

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

- **breadcrumbs**: Navigation path for the search context (null if not present)
- **pagination**: Current page, total pages, and URLs for next/previous pages
- **products**: Comprehensive list of search results including:
    - Product Name and Brand
    - Product ID and SKU
    - Price, Pre-discount Price, and Price Range (min/max)
    - Aggregate Ratings (rating value and review count)
    - Availability status (e.g., "in_stock")
    - Product Images (URLs and alt text)
    - Badges (e.g., "Sponsored", "New")
    - Product URL
- **recommendations**: Suggested products based on search
- **relatedSearches**: List of related search terms
- **searchMetadata**: Metadata regarding the search query and result counts
- **sponsoredProducts**: List of products promoted in search results

## Quick Start

### Prerequisites

- Node.js 14 or higher
- pip package manager (for Python) or npm (for Node.js)

### Installation

1. Install required dependencies:

```bash
npm install playwright cheerio
```

2. Get your ScrapeOps API key from [https://scrapeops.io/app/register/ai-scraper](https://scrapeops.io/app/register/ai-scraper)

3. Update the API key in the scraper:

```javascript
const API_KEY = "YOUR-API-KEY";
```

### Running the Scraper

1. Navigate to the scraper directory:

```bash
cd node/playwright/product_search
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

- `https://www.ulta.com/search?search=[QUERY]`
- `https://www.ulta.com/search?search=[QUERY]&page=[PAGE_NUMBER]`
- `https://www.ulta.com` (General navigation)

Example valid URLs:
- `https://www.ulta.com/search?search=hair+shampoo`
- `https://www.ulta.com/search?search=hair+shampoo&page=2`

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
| `pagination` | object | Object containing nested fields (currentPage, hasNextPage, etc.) |
| `products` | array | Array of objects representing individual product listings |
| `recommendations` | null | null value |
| `relatedSearches` | array | Array of strings for related search queries |
| `searchMetadata` | object | Object containing nested fields regarding search stats |
| `sponsoredProducts` | array | Array of products marked as sponsored |

### Field Descriptions

- **breadcrumbs** (null): Currently returns null for search pages.
- **pagination** (object): Contains navigation data including `currentPage` (number) and `nextPageUrl` (string).
- **products** (array): Contains a list of object items, each featuring `name`, `brand`, `price`, and `productId`.
- **recommendations** (null): Placeholder for recommended items if available.
- **relatedSearches** (array): Contains a list of related search terms found on the page.
- **searchMetadata** (object): Contains metadata about the search result set.
- **sponsoredProducts** (array): Contains a list of items that are paid advertisements.

For the `products` array, each item includes a `priceRange` object with `minPrice` and `maxPrice` numbers, and an `aggregateRating` object with `ratingValue` (number) and `reviewCount` (number).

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

This scraper uses **Playwright** with the **Stealth Plugin** to automate a headless Chromium browser. 

1. **Navigation**: The scraper launches a browser instance and navigates to the Ulta search URL. It uses a Residential Proxy configuration via ScrapeOps to mask the crawler's identity.
2. **Extraction**: Once the page is loaded, the HTML content is passed to **Cheerio**. Cheerio is used for its high-speed parsing capabilities to locate specific CSS selectors for product names, prices, and metadata.
3. **Data Processing**: The `DataPipeline` class manages the extracted objects, checking for duplicates using a Set of stringified keys.
4. **Storage**: Valid, unique items are streamed directly into a `.jsonl` file. This ensures that even if the process is interrupted, previously scraped data is preserved.
5. **Automation**: The script handles pagination by checking the `hasNextPage` flag and can be configured to iterate through multiple pages of results.

## Error Handling & Troubleshooting

- **Timeout Errors**: Ulta pages can be heavy. If the scraper fails to load, increase the `CONFIG.timeout` value.
- **Selector Breaking**: E-commerce sites frequently update their DOM. If fields return `null`, inspect the Ulta search page and update the `extractData` function selectors.
- **Rate Limiting**: If you receive 403 or 429 errors, ensure your ScrapeOps API key is valid and consider reducing `maxConcurrency`.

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
- **Scraper Code**: See `scraper/ulta_scraper_product_search_v1.js` for implementation details

## License

This scraper is provided as-is for educational and commercial use. Please ensure compliance with Ulta's Terms of Service and robots.txt when using this scraper.