# Ulta Product Category Scraper - Puppeteer (Node.js)

This industrial-grade web scraper is designed to extract comprehensive product listing data from Ulta category pages using Node.js and Puppeteer. It features advanced anti-bot bypass capabilities via ScrapeOps integration, allowing you to gather product details, pricing, ratings, and pagination data at scale while maintaining high success rates.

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

- **Category Metadata**: categoryId (string), categoryName (string), categoryUrl (string), and description (string).
- **Navigation Data**: breadcrumbs (array of objects containing name and URL) and subcategories (array).
- **Product Details**: Product name, brand, productId, and product URL.
- **Pricing & Availability**: Current price (number), pre-discount price (number), currency (string), and availability status.
- **Social Proof**: Rating (number) and reviewCount (number).
- **Media**: Image URLs (string) and bannerImage.
- **Pagination**: Current page, total pages, total results, and next/previous page URLs.
- **Filters**: appliedFilters (array).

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
cd node/puppeteer/product_category
```

2. Edit the URLs in `scraper/ulta_scraper_product_category_v1.js`:

```javascript
// In ulta_scraper_product_category_v1.js
const url = "https://www.ulta.com/shop/skin-care";
```

3. Run the scraper:

```bash
node ulta_scraper_product_category_v1.js
```

The scraper will generate a timestamped JSONL file (e.g., `Ulta_com_product_category_page_scraper_data_20260114_120000.jsonl`) containing all extracted data.

### Example Output

See `example-data/product_category.json` for a sample of the extracted data structure.

## Supported URLs

The scraper supports the following URL patterns:

- `https://www.ulta.com`
- `https://www.ulta.com/shop/skin-care`
- General Ulta category and sub-category listing pages.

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
| `appliedFilters` | array | Array of filters currently active on the page |
| `bannerImage` | string | URL of the category header image |
| `breadcrumbs` | array | Array of objects representing the navigation path |
| `categoryId` | string | Unique identifier for the category (e.g., "skin-care") |
| `categoryName` | string | Human-readable name of the category |
| `categoryUrl` | string | The source URL of the category page |
| `description` | string | SEO description or category introductory text |
| `pagination` | object | Object containing nested fields like totalPages and currentPage |
| `products` | array | Array of objects containing individual product data |
| `subcategories` | array | Array of objects for related sub-category links |

### Field Descriptions

- **appliedFilters** (array): Contains a list of items showing which filters were active during extraction.
- **bannerImage** (string): The URL for the promotional banner at the top of the category.
- **breadcrumbs** (array): Contains a list of object items including the name and URL of each parent category.
- **categoryId** (string): The slug or ID used by Ulta to identify the category (e.g., skin-care).
- **categoryName** (string): The title of the category as displayed on the page.
- **categoryUrl** (string): The absolute URL of the category being scraped.
- **description** (string): The text content describing the products in this category.
- **pagination** (object): Contains nested data including `totalResults`, `totalPages`, and `nextPageUrl`.
- **products** (array): Contains a list of object items, each representing a product with fields like `brand`, `price`, `rating`, and `image`.
- **subcategories** (array): Contains a list of object items representing deeper links within the current category.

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

This scraper uses **Puppeteer** with the **Stealth Plugin** to launch a headless browser instance, which helps bypass basic bot detection by mimicking real user behavior. It navigates to the specified Ulta category URL and waits for the content to render. 

Once the page is loaded, the HTML is passed to **Cheerio** for efficient parsing. The script identifies product containers and extracts data points like price, brand, and rating. It also captures category-level metadata and pagination links. To handle Ulta's sophisticated security, the scraper routes requests through the **ScrapeOps Residential Proxy** network. Finally, data is validated for duplicates using a `DataPipeline` class and saved line-by-line into a JSONL file.

## Error Handling & Troubleshooting

- **Timeout Errors**: Ulta pages can be heavy. If you encounter timeouts, increase the `CONFIG.timeout` value in the script.
- **Selector Failures**: E-commerce sites frequently update their DOM structure. If fields return `null`, inspect the page and update the `extractData` function selectors.
- **Proxy Issues**: If you receive 403 or 401 errors, ensure your ScrapeOps API key is active and has remaining credits.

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

This repository provides multiple implementations for scraping Ulta Product Category pages:

### Python Implementations

- [BeautifulSoup - Product Category](./python/BeautifulSoup/product_category/README.md)
- [Playwright - Product Category](./python/playwright/product_category/README.md)
- [Selenium - Product Category](./python/selenium/product_category/README.md)

### Node.js Implementations

- [Cheerio - Product Category](./node/cheerio-axios/product_category/README.md)
- [Playwright - Product Category](./node/playwright/product_category/README.md)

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
- **Scraper Code**: See `scraper/ulta_scraper_product_category_v1.js` for implementation details

## License

This scraper is provided as-is for educational and commercial use. Please ensure compliance with Ulta's Terms of Service and robots.txt when using this scraper.