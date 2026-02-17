# Ulta Product Category Scraper - Cheerio (Node.js)

This Node.js scraper efficiently extracts comprehensive product listing data from Ulta category pages using Axios and Cheerio. Designed for speed and reliability, it captures product details, pricing, ratings, and pagination metadata while utilizing ScrapeOps for enhanced request management.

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

- **appliedFilters (array)**: List of currently active filters on the category page
- **bannerImage (string)**: URL of the category header or hero banner image
- **breadcrumbs (array)**: Navigation path leading to the current category
- **categoryId (null)**: Internal category identifier (if available)
- **categoryName (string)**: The name of the category (e.g., "Skin Care")
- **categoryUrl (string)**: The canonical URL of the category page
- **description (string)**: SEO or marketing description of the category
- **pagination (object)**: Metadata including current page, total results, and next/prev page URLs
- **products (array)**: List of product objects containing name, brand, price, rating, review count, and availability
- **subcategories (array)**: List of related or child categories linked from the page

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
cd node/cheerio-axios/product_category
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

- `https://www.ulta.com/shop/[category-name]`
- `https://www.ulta.com/shop/skin-care`
- `https://www.ulta.com/shop/makeup`
- `https://www.ulta.com/shop/hair`

Example URL: `https://www.ulta.com/shop/skin-care`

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
| `appliedFilters` | array | List of active filter strings |
| `bannerImage` | string | URL of the category banner image |
| `breadcrumbs` | array | List of objects with `name` and `url` |
| `categoryId` | null | Unique identifier for the category |
| `categoryName` | string | Display name of the category |
| `categoryUrl` | string | Full URL of the category |
| `description` | string | Text description of the category |
| `pagination` | object | Contains `totalResults`, `currentPage`, and navigation links |
| `products` | array | List of product objects (name, price, brand, etc.) |
| `subcategories` | array | List of related category links |

### Field Descriptions

- **appliedFilters** (array): Contains a list of items currently filtering the view.
- **bannerImage** (string): The primary visual image link for the category.
- **breadcrumbs** (array): Navigation hierarchy (e.g., Home > Skin Care).
- **categoryId** (null): Usually null unless extracted from specific page metadata.
- **categoryName** (string): The title of the page/category.
- **categoryUrl** (string): The direct link to the category.
- **description** (string): The summary text found at the top or bottom of the page.
- **pagination** (object): Details about the result set size and paging status.
- **products** (array): The main list of product results.
- **subcategories** (array): Links to more specific categories within the current one.

### Field Details
**Product Object Structure:**
- `name`: Product title (string)
- `brand`: Manufacturer name (string)
- `price`: Current selling price (number)
- `rating`: Star rating (number)
- `reviewCount`: Number of reviews (number)
- `url`: Product detail page URL (string)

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

The scraper follows a structured workflow to extract data efficiently:
1. **Request Initiation**: Uses `axios` to send a GET request to the target Ulta category URL. If a ScrapeOps API key is provided, the request is routed through the ScrapeOps Proxy API.
2. **HTML Parsing**: The raw HTML response is loaded into `cheerio`, which allows for jQuery-like selection of DOM elements.
3. **Data Extraction**: The `extractData` function targets specific CSS selectors to pull out category metadata (breadcrumbs, banners) and iterates over product card elements to build the `products` array.
4. **URL Normalization**: A helper function ensures all extracted relative links are converted into absolute URLs.
5. **Data Pipeline**: Extracted items are passed through a `DataPipeline` class which checks for duplicates and appends the structured data to a JSONL file.
6. **Persistence**: Data is saved incrementally to prevent data loss in case of a crash during long-running scrapes.

## Error Handling & Troubleshooting

- **Missing Selectors**: If Ulta updates their website layout, selectors may return `null`. Check the logs to identify which fields are failing.
- **Rate Limiting**: If you receive 403 or 429 status codes, ensure your ScrapeOps API key is active and consider reducing concurrency.
- **Network Timeouts**: The `CONFIG.timeout` is set to 30 seconds; increase this if scraping very large pages or using slow proxy nodes.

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
- **Scraper Code**: See `scraper/ulta_scraper_product_category_v1.js` for implementation details

## License

This scraper is provided as-is for educational and commercial use. Please ensure compliance with Ulta's Terms of Service and robots.txt when using this scraper.