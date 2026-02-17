# Ulta Product Data Scraper - Cheerio (Node.js)

This high-performance Node.js scraper is designed to extract comprehensive product information from Ulta.com using the Cheerio and Axios libraries. By leveraging the ScrapeOps Proxy API, it effectively bypasses anti-bot protections to retrieve structured data including pricing, ratings, reviews, and detailed product specifications in a reliable JSONL format.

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

- **Product Identity**: Name (string), Product ID (string), and Brand (string).
- **Pricing & Availability**: Current Price (number), Pre-discount Price (null/number), Currency (string), and Stock Availability (string).
- **Media**: Images (array of objects with URLs and alt text) and Videos (array).
- **Ratings & Reviews**: Aggregate Rating (object with value, count, and scale) and individual Reviews (array).
- **Product Details**: Description (string), Category (string), and Features (array of strings).
- **Technical Specs**: Serial Numbers (array) and Specifications (array of key-value objects).
- **Metadata**: Source URL and Seller information.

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
cd node/cheerio-axios/product_data
```

2. Edit the URLs in `scraper/ulta_scraper_product_data_v1.js`:

```javascript
// In ulta_scraper_product_data_v1.js
const url = "https://www.ulta.com/p/lightweight-scalp-serum-thinning-hair-pimprod2053188?sku=2644738";
```

3. Run the scraper:

```bash
node ulta_scraper_product_data_v1.js
```

The scraper will generate a timestamped JSONL file (e.g., `Ulta_com_product_data_page_scraper_data_20260114_120000.jsonl`) containing all extracted data.

### Example Output

See `example-data/product_data.json` for a sample of the extracted data structure.

## Supported URLs

The scraper supports the following URL patterns:

- `https://www.ulta.com/p/[product-slug]-[product-id]`
- `https://www.ulta.com/p/[product-slug]-[product-id]?sku=[sku-id]`

**Example valid URL:**
`https://www.ulta.com/p/lightweight-scalp-serum-thinning-hair-pimprod2053188?sku=2644738`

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
| `aggregateRating` | object | Object containing nested fields |
| `availability` | string | String value |
| `brand` | string | String value |
| `category` | string | String value |
| `currency` | string | String value |
| `description` | string | String value |
| `features` | array | Array of strings |
| `images` | array | Array of objects |
| `name` | string | String value |
| `preDiscountPrice` | null | null value |
| `price` | integer | Numeric value |
| `productId` | string | String value |
| `reviews` | array | Array of objects |
| `seller` | object | Object containing nested fields |
| `serialNumbers` | array | Array of objects |
| `specifications` | array | Array of objects |
| `url` | string | String value |
| `videos` | array | Array |

### Field Descriptions

- **aggregateRating** (object): Contains ratingValue, reviewCount, bestRating, and worstRating.
- **availability** (string): Current stock status, e.g., "in_stock".
- **brand** (string): The manufacturer or brand name (e.g., NUTRAFOL).
- **category** (string): The breadcrumb or category the product belongs to.
- **currency** (string): The currency code (e.g., USD).
- **description** (string): Long-form text describing the product benefits and usage.
- **features** (array): Contains a list of string items highlighting key product benefits.
- **images** (array): Contains a list of objects with `url` and `alt_text`.
- **name** (string): The full title of the product.
- **preDiscountPrice** (null): Original price before sales; null if no discount is active.
- **price** (integer): The current active price of the item.
- **productId** (string): The unique Ulta product identifier (PIM ID).
- **reviews** (array): Contains a list of individual review object items.
- **seller** (object): Details about the merchant selling the product.
- **serialNumbers** (array): List of GTIN, MPN, or SKU identifiers.
- **specifications** (array): Key-value pairs of technical product details.
- **url** (string): The canonical URL of the scraped product page.
- **videos** (array): List of video assets associated with the product.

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

This scraper uses a static extraction approach centered around **Axios** for HTTP requests and **Cheerio** for HTML parsing. 
1. **Request Initiation**: The script sends a request to the target Ulta URL via the ScrapeOps Proxy API. 
2. **HTML Parsing**: Once the HTML is returned, Cheerio loads the DOM, allowing the script to use jQuery-like selectors to find specific data points.
3. **Data Extraction**: The `extractData` function targets specific classes and IDs to pull product attributes, handling structured lists like features and images through map functions.
4. **Data Pipeline**: Extracted objects are passed to a `DataPipeline` class which checks for duplicates and appends the data to a local JSONL file.
5. **Concurrency & Retries**: The script includes a retry mechanism to handle transient network errors or proxy timeouts.

## Error Handling & Troubleshooting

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

The scraper includes retry logic with configurable retry attempts and exponential backoff. If a request fails due to network issues, the `maxRetries` setting in the `CONFIG` object determines how many times the scraper will attempt to re-fetch the page.

## Alternative Implementations

This repository provides multiple implementations for scraping Ulta Product Data pages:

### Python Implementations

- [BeautifulSoup - Product Data](./python/BeautifulSoup/product_data/README.md)
- [Playwright - Product Data](./python/playwright/product_data/README.md)
- [Selenium - Product Data](./python/selenium/product_data/README.md)

### Node.js Implementations

- [Playwright - Product Data](./node/playwright/product_data/README.md)
- [Puppeteer - Product Data](./node/puppeteer/product_data/README.md)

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
- **Example Output**: See `example-data/product_data.json` for sample data structure
- **Scraper Code**: See `scraper/ulta_scraper_product_data_v1.js` for implementation details

## License

This scraper is provided as-is for educational and commercial use. Please ensure compliance with Ulta's Terms of Service and robots.txt when using this scraper.