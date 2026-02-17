# Ulta Product Search Scraper - Cheerio (Node.js)

This efficient Node.js scraper allows you to extract comprehensive product listing data from Ulta search result pages. Utilizing the power of Cheerio and Axios, it captures product details, pricing, ratings, and pagination information, making it ideal for market research and competitive analysis on Ulta.com.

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

- **Product Name**: The full title of the beauty product (string)
- **Brand**: The manufacturer or brand name (string)
- **Pricing**: Current price (number), currency, and price ranges for variants
- **Ratings & Reviews**: Aggregate rating values, review counts, and best/worst rating scales
- **Product Identifiers**: Product IDs and SKU values
- **Availability**: Current stock status (string)
- **Images**: Product image URLs and alternative text (array)
- **Badges**: Special labels like "Sponsored" or "New"
- **Pagination**: Current page, next page URLs, and navigation status
- **Seller Info**: Details about the merchant (typically Ulta Beauty)

## Quick Start

### Prerequisites

- Node.js 14 or higher
- pip package manager (for Python) or npm (for Node.js)

### Installation

1. Install required dependencies:

```bash
npm install cheerio axios
```

2. Get your ScrapeOps API key from [https://scrapeops.io/app/register/ai-scraper](https://scrapeops.io/app/register/ai-scraper)

3. Update the API key in the scraper:

```javascript
const API_KEY = "YOUR-API-KEY";
```

### Running the Scraper

1. Navigate to the scraper directory:

```bash
cd node/cheerio-axios/product_search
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
- `https://www.ulta.com/search?search=[QUERY]&page=[NUMBER]`
- `https://www.ulta.com/[CATEGORY_PATH]` (where product listings are present)

Examples:
- `https://www.ulta.com/search?search=hair+shampoo`
- `https://www.ulta.com/search?search=moisturizer&page=2`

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
| `pagination` | object | Object containing pagination status and next/prev links |
| `products` | array | List of product objects containing details like name, price, and brand |
| `recommendations` | null | null value |
| `relatedSearches` | null | null value |
| `searchMetadata` | object | Metadata regarding the search execution and results |
| `sponsoredProducts` | null | null value |

### Field Descriptions

- **breadcrumbs** (null): Currently not extracted for search pages.
- **pagination** (object): Includes `currentPage`, `hasNextPage`, `nextPageUrl`, and `totalPages`.
- **products** (array): The main list of result items. Each item includes `name`, `brand`, `price`, and `productId`.
- **recommendations** (null): Placeholder for recommended items.
- **relatedSearches** (null): Placeholder for suggested search terms.
- **searchMetadata** (object): Contains internal search tracking and result counts.
- **sponsoredProducts** (null): Placeholder for specifically flagged sponsored listings.

**Field Details:**
The `products` array items contain a nested `aggregateRating` object with `ratingValue` (float) and `reviewCount` (integer). The `variants` object provides a `variantCount` to indicate if the product comes in different sizes or colors.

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

This scraper uses **Node.js** with **Axios** for HTTP requests and **Cheerio** for HTML parsing. 
1. **Request**: It sends a GET request to the Ulta search URL. To bypass basic blocks, it routes requests through the **ScrapeOps Proxy API**.
2. **Parsing**: Once the HTML is retrieved, Cheerio loads the document, allowing the scraper to use jQuery-like selectors to find product containers.
3. **Extraction**: It iterates through product cards, extracting structured data such as prices (parsed as numbers), image URLs (converted to absolute paths), and brand names.
4. **Data Pipeline**: The extracted data is passed through a `DataPipeline` class which checks for duplicates and writes the results line-by-line into a `.jsonl` file to ensure memory efficiency.
5. **Pagination**: The scraper identifies the "Next Page" link from the pagination controls to facilitate multi-page crawling.

## Error Handling & Troubleshooting

- **Missing Selectors**: If Ulta updates their website layout, selectors may return `null`. The scraper includes `try-catch` blocks within the `extractData` function to prevent the entire process from crashing.
- **Rate Limiting**: If you receive 403 or 429 errors, increase the `maxRetries` in the `CONFIG` object or check your ScrapeOps dashboard for usage limits.
- **Network Timeouts**: The `CONFIG.timeout` is set to 30000ms. If the site is slow, you may need to increase this value.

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
- **Scraper Code**: See `scraper/ulta_scraper_product_search_v1.js` for implementation details

## License

This scraper is provided as-is for educational and commercial use. Please ensure compliance with Ulta's Terms of Service and robots.txt when using this scraper.