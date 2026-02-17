# Ulta Product Data Scraper - Puppeteer (Node.js)

This professional-grade Node.js scraper is designed to extract comprehensive product information from Ulta.com using Puppeteer and Cheerio. It leverages browser automation to handle dynamic content and integrates seamlessly with ScrapeOps to bypass anti-bot protections, ensuring reliable data extraction for e-commerce analysis and monitoring.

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

- **Product Identity**: Name (string), Product ID (string), and Brand (string)
- **Pricing**: Current Price (number), Currency (string), and Pre-discount price (if available)
- **Ratings**: Aggregate rating object including rating value, review count, and best/worst ratings
- **Media**: High-resolution Images (array of objects with URLs and alt text) and Videos (array)
- **Product Details**: Full Description (string), Category (string), and Specifications (array)
- **Availability**: Stock status (string) and Seller information (object)
- **Additional Data**: Product features (array), Serial numbers, and Review snippets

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
cd node/puppeteer/product_data
```

2. Edit the URLs in `scraper/ulta_scraper_product_data_v1.js`:

```javascript
// In ulta_scraper_product_data_v1.js
const url = "https://example.com/product";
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

- `https://www.ulta.com`
- `https://www.ulta.com/p/[product-slug]-[product-id]`
- `https://www.ulta.com/p/lightweight-scalp-serum-thinning-hair-pimprod2053188`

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
| `videos` | array | Array of objects |

### Field Descriptions

- **aggregateRating** (object): Contains nested data such as `ratingValue`, `reviewCount`, `bestRating`, and `worstRating`.
- **availability** (string): Current stock status, e.g., "in_stock".
- **brand** (string): The manufacturer or brand name (e.g., "NUTRAFOL").
- **category** (string): The product category breadcrumb (e.g., "Oils & Serums").
- **currency** (string): Three-letter currency code (e.g., "USD").
- **description** (string): Full text description of the product.
- **features** (array): Contains a list of string items highlighting key product benefits.
- **images** (array): Contains a list of object items with `url` and `alt_text`.
- **name** (string): Full product title as displayed on the page.
- **preDiscountPrice** (null): The original price before any discounts were applied.
- **price** (integer): The current selling price in integer format.
- **productId** (string): Unique identifier used by Ulta (e.g., "pimprod2053188").
- **reviews** (array): Contains a list of object items representing user reviews.
- **seller** (object): Contains nested data about the merchant.
- **serialNumbers** (array): Contains a list of object items for SKUs or specific identifiers.
- **specifications** (array): Contains a list of object items for technical details.
- **url** (string): The source URL of the product page.
- **videos** (array): Contains a list of object items pointing to video assets.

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

The scraper uses **Puppeteer** to launch a headless browser and navigate to the specified Ulta product URLs. It employs the `StealthPlugin` to minimize detection by anti-bot systems. Once the page is loaded, the scraper captures the full HTML content and passes it to **Cheerio** for efficient parsing. 

The extraction logic identifies structured data within the HTML (such as JSON-LD blocks or specific CSS selectors) to populate the product schema. Extracted data is then passed through a `DataPipeline` class which checks for duplicates based on the URL and Product ID before appending the result as a new line in a local `.jsonl` file.

## Error Handling & Troubleshooting

If the scraper fails to extract data, check the following:
- **Selector Mismatch**: Ulta may update their website layout. Check if the selectors in `extractData` still match the live site.
- **Rate Limiting**: If you receive 403 or 429 errors, ensure your ScrapeOps API key is active and that you are using the residential proxy configuration.
- **Timeout Issues**: For slow-loading pages, increase the `CONFIG.timeout` value.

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

This repository provides multiple implementations for scraping Ulta Product Data pages:

### Python Implementations

- [BeautifulSoup - Product Data](./python/BeautifulSoup/product_data/README.md)
- [Playwright - Product Data](./python/playwright/product_data/README.md)
- [Selenium - Product Data](./python/selenium/product_data/README.md)

### Node.js Implementations

- [Cheerio - Product Data](./node/cheerio-axios/product_data/README.md)
- [Playwright - Product Data](./node/playwright/product_data/README.md)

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