# Ulta Scrapers - Node.js

[![Node.js](https://img.shields.io/badge/Node.js-14+-339933?logo=node.js&logoColor=white)](https://nodejs.org/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](../LICENSE)
[![ScrapeOps](https://img.shields.io/badge/ScrapeOps-Integrated-orange.svg)](https://scrapeops.io)

Efficient Node.js web scrapers for Ulta.com using Cheerio, Playwright, and Puppeteer to extract product details, search results, and category listings.

This repository provides a comprehensive suite of Node.js tools designed to scrape Ulta.com. Utilizing industry-leading frameworks like Cheerio for speed and Playwright/Puppeteer for handling dynamic content, these scrapers allow you to extract high-quality beauty product data, pricing, and inventory information at scale.

## 📊 What Data You Can Scrape

These Node.js scrapers extract data from Ulta.com:

- **Product Data**: Extract detailed information from individual product pages, including SKU, price, brand, ingredients, and descriptions.
- **Product Search**: Scrape search result pages to gather product listings, ratings, and URLs for specific search queries.
- **Product Category**: Automate the extraction of entire product catalogs by navigating through Ulta's category and sub-category structures.

## 📁 Scraper Structure

Each scraper type in the Ulta repository follows this structure:

```
{framework}/
├── product_data/
│   ├── scraper/
│   │   └── ulta_scraper_product_v1.js
│   ├── example/
│   │   └── product.json
│   └── README.md
├── product_search/
│   ├── scraper/
│   │   └── ulta_scraper_product_search_v1.js
│   ├── example/
│   │   └── product_search.json
│   └── README.md
├── product_category/
│   ├── scraper/
│   │   └── ulta_scraper_product_category_v1.js
│   ├── example/
│   │   └── product_category.json
│   └── README.md
├── reviews/          # Coming soon
└── sellers/          # Coming soon
```

Each scraper directory contains:
- `scraper/` - Implementation files
- `example/` - Sample JSON output files
- `README.md` - Detailed documentation for that scraper

## 🚀 Features

- **Multiple Framework Support**: Cheerio, Playwright, Puppeteer
- **Production-Ready**: Battle-tested scrapers with error handling and retry logic
- **Anti-Bot Protection**: Optional ScrapeOps support that may help with proxy rotation and request optimization
- **Comprehensive Data Extraction**: Product data, search results, and category listings
- **JSONL Output Format**: Efficient, line-by-line JSON output for easy processing
- **Well-Documented**: Detailed READMEs for each scraper with examples and troubleshooting
- **Active Maintenance**: Regular updates to handle Ulta's changing HTML structure

## 📋 Requirements

- **Node.js**: Node.js 14 or higher
- **npm**: npm
- **ScrapeOps API Key**: Free tier available at [https://scrapeops.io/app/register/ai-scraper](https://scrapeops.io/app/register/ai-scraper)
- **Virtual Environment** (recommended): For dependency isolation

## 🎯 Quick Start

1. **Choose a framework** based on your needs (see comparison below)
2. **Navigate to the framework directory** and follow its README for setup
3. **Get your ScrapeOps API key** from [https://scrapeops.io/app/register/ai-scraper](https://scrapeops.io/app/register/ai-scraper)

For framework-specific setup and usage, see:
- [Cheerio](./cheerio-axios/README.md)
- [Playwright](./playwright/README.md)
- [Puppeteer](./puppeteer/README.md)

## 📚 Supported Frameworks

| Framework | Type | Best For | Performance | Complexity | JavaScript Support |
|-----------|------|----------|-------------|------------|-------------------|
| **Cheerio** | HTTP Library | Rapid extraction from static HTML | Very Fast | Easy | No |
| **Playwright** | Browser | Modern web apps, complex interactions | Medium | Medium | Yes |
| **Puppeteer** | Browser | Chrome-specific automation, SPAs | Medium | Medium | Yes |

### Framework Documentation

- **Cheerio**: [README](./cheerio-axios/README.md) | [Official Docs](https://cheerio.js.org/)
- **Playwright**: [README](./playwright/README.md) | [Official Docs](https://playwright.dev/)
- **Puppeteer**: [README](./puppeteer/README.md) | [Official Docs](https://pptr.dev/)

## 🛡️ Anti-Bot Protection

All scrapers can integrate with **ScrapeOps** to help handle Ulta's anti-bot measures:

- **Proxy Rotation**: May help distribute requests across multiple IP addresses
- **Request Header Optimization**: May optimize headers to reduce detection
- **Rate Limiting Management**: Built-in rate limiting and retry logic

**Note**: Anti-bot measures vary by site and may change over time. CAPTCHA challenges may occur and cannot be guaranteed to be resolved automatically. Using proxies and browser automation can help reduce blocking, but effectiveness depends on the target site's specific anti-bot measures.

**Free Tier Available**: ScrapeOps offers a generous free tier perfect for testing and small-scale scraping.

Get your API key at [https://scrapeops.io/app/register/ai-scraper](https://scrapeops.io/app/register/ai-scraper)

## 📦 Output Format

All scrapers output data in **JSONL format** (one JSON object per line):

- **Efficient**: Each line is a complete JSON object
- **Streamable**: Process line-by-line without loading entire file
- **Database-Friendly**: Easy to import into databases
- **Large Dataset Support**: Handles millions of records efficiently

Example output file: `ulta_com_product_page_scraper_data_20260114_120000.jsonl`

## 🤔 Choosing the Right Framework

Choosing the right tool depends on your specific requirements:

- **Use Cheerio (HTTP)** if speed is your top priority and the data is available in the initial HTML source. It is the most cost-effective solution as it uses minimal CPU and memory.
- **Use Playwright or Puppeteer (Browser)** if Ulta uses heavy JavaScript to render prices or product variations that Cheerio cannot see.
- **Performance Considerations**: Browser-based scraping is significantly slower than HTTP-based scraping. Only use Playwright/Puppeteer if the data is hidden behind JS execution.
- **Complexity vs Capability**: Cheerio is easier to maintain but limited. Playwright offers the best modern API for handling complex site interactions like scrolling or clicking "Load More" buttons.

## ⚠️ Common Issues & Solutions

- **Installation Problems**: Ensure you run `npm install` in the specific framework directory. For Playwright/Puppeteer, ensure browser binaries are downloaded.
- **Dependency Conflicts**: Use a clean `node_modules` folder and ensure your Node.js version meets the minimum requirements (v14+).
- **Anti-bot Blocking**: If you receive 403 Forbidden errors, ensure your ScrapeOps API key is active and that you are using the proxy rotation features.
- **Selector Changes**: Ulta frequently updates its class names. If a scraper returns empty data, check the `scraper/` file and update the CSS selectors to match the current site structure.
- **Performance Issues**: If browser scrapers are too slow, try disabling image loading or switching to the Cheerio implementation if the data is present in the page source.

## 🔗 Alternative Implementations

This repository also provides Python implementations:

- [Python Scrapers](../python/README.md)

## 📖 Best Practices

1. **Use Virtual Environments**: Isolate dependencies per project
2. **Respect Rate Limits**: Use appropriate delays and concurrency settings
3. **Monitor ScrapeOps Usage**: Track your API usage in the ScrapeOps dashboard
4. **Handle Errors Gracefully**: Implement proper error handling and logging
5. **Validate URLs**: Ensure URLs are valid Ulta pages before scraping
6. **Update Selectors Regularly**: Ulta may change HTML structure
7. **Test Regularly**: Test scrapers regularly to catch breaking changes early
8. **Handle Missing Data**: Some products may not have all fields; handle null values appropriately
9. **Browser Management**: For browser automation, ensure proper cleanup and resource management
10. **Use JSONL Format**: Efficient for large datasets and streaming processing

## 📚 Resources & Documentation

### Framework Documentation
- **Cheerio**: [Official Docs](https://cheerio.js.org/)
- **Playwright**: [Official Docs](https://playwright.dev/)
- **Puppeteer**: [Official Docs](https://pptr.dev/)

### External Resources
- **ScrapeOps Documentation**: [https://scrapeops.io/docs/intro/](https://scrapeops.io/docs/intro/)
- **Node.js Documentation**: https://nodejs.org/docs/

### Project Resources
- **Root README**: [../README.md](../README.md) - Overview of all implementations
- **Framework READMEs**: See individual framework directories for specific guides
- **Scraper READMEs**: See individual scraper directories for detailed documentation

## ⚖️ License

This scraper is provided as-is for educational and commercial use. Please ensure compliance with Ulta's Terms of Service and robots.txt when using these scrapers.

See [LICENSE](../LICENSE) for full license details.

## ⚠️ Disclaimer

This software is provided for educational and commercial purposes. Users are responsible for ensuring their use complies with:

- Ulta's Terms of Service
- Ulta's robots.txt
- Applicable laws and regulations
- Rate limiting and respectful scraping practices

The authors and contributors are not responsible for any misuse of this software.