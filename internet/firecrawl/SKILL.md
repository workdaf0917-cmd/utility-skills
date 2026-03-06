---
name: firecrawl
description: Firecrawl MCP server documentation - web scraping and crawling API for converting websites to LLM-ready data
---

# Firecrawl Skill

Expert assistance with Firecrawl - the API service that converts websites into LLM-ready markdown, HTML, JSON, and structured data.

## When to Use This Skill

This skill should be triggered when:
- Scraping web pages or entire websites for LLM processing
- Converting web content to markdown, JSON, or structured data
- Implementing web crawling with URL discovery
- Searching the web and extracting content from results
- Extracting structured data from web pages using AI
- Handling authenticated web scraping (cookie-based)
- Working with proxies for web scraping
- Interacting with dynamic web pages (JavaScript-rendered content)
- Building AI agents that need live web data access
- Integrating Firecrawl with workflow automation platforms (Dify, Zapier, n8n, etc.)

## Quick Reference

### Basic Scraping

**Scrape a single page and get markdown:**

```python
from firecrawl import FirecrawlApp

app = FirecrawlApp(api_key="fc-YOUR_API_KEY")

# Scrape a URL
result = app.scrape_url("https://example.com", {
    'formats': ['markdown']
})

print(result['markdown'])
```

**Scrape with multiple formats:**

```javascript
import FirecrawlApp from '@mendable/firecrawl-js';

const app = new FirecrawlApp({apiKey: "fc-YOUR_API_KEY"});

const result = await app.scrapeUrl('https://example.com', {
  formats: ['markdown', 'html', 'screenshot', 'links']
});

console.log(result);
```

### Structured Data Extraction

**Extract structured data with schema:**

```python
app.scrape_url("https://example.com/product", {
    'formats': ['json'],
    'json': {
        'schema': {
            'type': 'object',
            'properties': {
                'product_name': {'type': 'string'},
                'price': {'type': 'number'},
                'description': {'type': 'string'}
            }
        }
    }
})
```

**Extract without schema (AI-powered):**

```javascript
const result = await app.scrapeUrl('https://news.ycombinator.com', {
  formats: ['json'],
  json: {
    prompt: 'Extract the top 5 posts with their titles, points, and authors'
  }
});
```

### Crawling Websites

**Crawl entire website:**

```python
# Crawl a website
crawl_result = app.crawl_url('https://docs.example.com', {
    'limit': 100,
    'scrapeOptions': {
        'formats': ['markdown']
    }
})

for page in crawl_result:
    print(f"URL: {page['url']}")
    print(f"Content: {page['markdown']}")
```

**Async crawl with status checking:**

```javascript
// Start crawl job
const crawl = await app.asyncCrawlUrl('https://docs.example.com', {
  limit: 50,
  scrapeOptions: {
    formats: ['markdown', 'links']
  }
});

// Check status
const status = await app.checkCrawlStatus(crawl.id);
console.log(status);
```

### Web Search

**Search and scrape results:**

```python
search_result = app.search("firecrawl python tutorial", {
    'limit': 5,
    'scrapeOptions': {
        'formats': ['markdown']
    }
})

for result in search_result:
    print(f"Title: {result['title']}")
    print(f"URL: {result['url']}")
    print(f"Content: {result['markdown']}")
```

**Filtered search with categories:**

```javascript
const results = await app.search('react best practices', {
  limit: 10,
  categories: ['github', 'research'],
  scrapeOptions: {
    formats: ['markdown']
  }
});
```

### Map URLs

**Get all URLs from a website:**

```python
# Fast URL discovery
urls = app.map_url('https://example.com')

print(f"Found {len(urls)} URLs")
for url in urls:
    print(url)
```

### Authenticated Scraping

**Scrape with cookies:**

```python
result = app.scrape_url("https://internal-app.com/dashboard", {
    'formats': ['markdown'],
    'headers': {
        'Cookie': 'auth-token=your-session-token-here'
    }
})
```

### Dynamic Page Interactions

**Use actions to interact before scraping:**

```javascript
const result = await app.scrapeUrl('https://google.com', {
  formats: ['screenshot', 'markdown'],
  actions: [
    { type: 'wait', milliseconds: 2000 },
    { type: 'type', selector: 'textarea[name="q"]', text: 'Firecrawl' },
    { type: 'wait', milliseconds: 1000 },
    { type: 'click', selector: 'input[value="Google Search"]' },
    { type: 'wait', milliseconds: 3000 },
    { type: 'screenshot' }
  ]
});
```

### Location & Proxy Configuration

**Use specific proxy location:**

```python
result = app.scrape_url("https://example.com", {
    'formats': ['markdown'],
    'location': {
        'country': 'BR'  # Brazil
    },
    'proxy': 'stealth'  # or 'basic', 'auto'
})
```

## Key Concepts

### Output Formats

Firecrawl supports multiple output formats that can be combined:

- **`markdown`**: Clean markdown suitable for LLMs
- **`html`**: Cleaned HTML
- **`rawHtml`**: Original HTML with no modifications
- **`json`**: Structured data extraction (with or without schema)
- **`screenshot`**: Page screenshots (PNG/JPEG)
- **`links`**: All links found on the page
- **`images`**: All image URLs
- **`branding`**: Brand identity extraction (colors, fonts, design system)

### Proxy Types

- **`basic`**: Fast proxies for sites with basic/no anti-bot protection
- **`stealth`**: Advanced proxies for sites with sophisticated anti-bot systems (slower, more reliable, +4 credits)
- **`auto`**: Automatically retries with stealth if basic fails

### Actions

Interact with pages before scraping:
- `wait`: Pause execution
- `click`: Click elements
- `type`: Type text into inputs
- `scroll`: Scroll the page
- `screenshot`: Take screenshots at specific points

### Cost Management

- Basic scrape: 1 credit per page
- PDF parsing: 1 credit per PDF page
- Stealth proxy: +4 credits per page
- JSON mode: +4 credits per page
- Search: 2 credits per 10 results (+ scraping costs if enabled)

## Reference Files

This skill includes comprehensive documentation in `references/`:

### api.md
**39 pages** - Complete API reference covering:
- **Authenticated Scraping**: Cookie-based authentication for protected content
- **Scraping**: Convert URLs to markdown, JSON, HTML, screenshots
- **Structured Data Extraction**: Extract data with or without schemas
- **Actions**: Interact with dynamic pages (click, type, wait, scroll)
- **Location & Language**: Proxy configuration and localization

### features.md
**29 pages** - Feature documentation including:
- **Search**: Web search with content scraping
- **Search Categories**: GitHub, research, PDF-specific searches
- **Image Search**: HD image discovery with size filtering
- **Proxies**: Location-based proxy selection and types
- **Integrations**: Dify, Zapier, n8n, and other platforms

### getting_started.md
**3 pages** - Quick start guide covering:
- Installation and API key setup
- Basic scraping examples
- Crawling websites
- JSON mode and structured extraction
- Open source vs Cloud features

### mcp_server.md
MCP (Model Context Protocol) server setup and usage

### sdk.md
SDK documentation for Python, Node.js, Go, and Rust

### other.md
Additional guides and advanced topics

## Working with This Skill

### For Beginners

1. **Start with basic scraping**: Use `references/getting_started.md` to understand core concepts
2. **Try simple examples**: Copy examples from the Quick Reference above
3. **Understand formats**: Learn about `markdown`, `html`, `json`, and `screenshot` formats
4. **Set up authentication**: Get your API key from [firecrawl.dev/app](https://firecrawl.dev/app)

### For Intermediate Users

1. **Structured extraction**: Use `references/api.md` to learn JSON mode and schema-based extraction
2. **Actions**: Interact with dynamic pages using actions (click, type, wait)
3. **Search API**: Combine search with scraping for comprehensive data gathering
4. **Proxies**: Configure location-based proxies and stealth mode

### For Advanced Users

1. **Authenticated scraping**: Extract cookies and scrape behind authentication
2. **Workflow integration**: Connect Firecrawl to Dify, n8n, or custom workflows
3. **Cost optimization**: Fine-tune proxy settings, formats, and limits
4. **Batch operations**: Use Map → Crawl patterns for large-scale extraction

### Navigation Tips

- **Need to scrape one page?** → Check `references/api.md` under "Scrape"
- **Want to crawl a website?** → See `references/getting_started.md` under "Crawling"
- **Extracting structured data?** → Look at "Extract structured data" in `references/api.md`
- **Working with authentication?** → Review "Authenticated Scraping" in `references/api.md`
- **Setting up integrations?** → Check platform-specific guides in `references/features.md`

## Common Patterns

### Pattern 1: Map → Filter → Scrape
```python
# 1. Map all URLs
urls = app.map_url('https://docs.example.com')

# 2. Filter URLs
blog_urls = [url for url in urls if '/blog/' in url]

# 3. Scrape filtered URLs
for url in blog_urls:
    content = app.scrape_url(url, {'formats': ['markdown']})
```

### Pattern 2: Search → Extract → Process
```python
# 1. Search for relevant pages
results = app.search("machine learning tutorials", {'limit': 10})

# 2. Extract structured data
for result in results:
    data = app.scrape_url(result['url'], {
        'formats': ['json'],
        'json': {'prompt': 'Extract tutorial title, difficulty, and topics'}
    })

    # 3. Process data
    process_tutorial(data)
```

### Pattern 3: Authenticated Crawl
```python
# 1. Login manually and extract cookie
# 2. Use cookie in crawl
crawl_result = app.crawl_url('https://internal-tool.com', {
    'limit': 50,
    'scrapeOptions': {
        'formats': ['markdown'],
        'headers': {
            'Cookie': 'session=abc123...'
        }
    }
})
```

## Resources

### Official Links
- **Documentation**: [docs.firecrawl.dev](https://docs.firecrawl.dev)
- **API Reference**: [docs.firecrawl.dev/api-reference/v2-introduction](https://docs.firecrawl.dev/api-reference/v2-introduction)
- **Get API Key**: [firecrawl.dev/app](https://firecrawl.dev/app)
- **GitHub**: [github.com/mendableai/firecrawl](https://github.com/mendableai/firecrawl)

### Integrations
- **AI Frameworks**: LangChain, LlamaIndex, CrewAI, Composio
- **Low-Code**: Dify, Langflow, Flowise AI, Pipedream
- **Automation**: Zapier, Make, n8n, Pabbly Connect

### SDKs
- **Python**: `pip install firecrawl-py`
- **Node.js**: `npm install @mendable/firecrawl-js`
- **Go**: Community SDK (v1)
- **Rust**: Community SDK (v1)

## Notes

- **API Version**: This documentation covers Firecrawl v2 API
- **Rate Limits**: Applied to all endpoints; 429 status when exceeded
- **Credit System**: Different features consume different credit amounts
- **Proxy Locations**: 26+ countries available (see `references/features.md`)
- **Cookie Security**: Never commit cookies to version control; treat as passwords
- **Actions Best Practice**: Always use `wait` actions before/after interactions

## Troubleshooting

### Common Issues

**401 Unauthorized Errors**:
- Cookie has expired
- Cookie copied incorrectly
- Session invalidated on server
- Re-extract cookies after fresh login

**Scraping Failures**:
- Try `proxy: 'stealth'` for sites with anti-bot protection
- Use `proxy: 'auto'` to automatically retry with stealth
- Add `wait` actions for dynamic content

**Rate Limiting**:
- Reduce concurrent requests
- Add delays between requests
- Monitor for 429 responses
- Implement exponential backoff

## Updating

To refresh this skill with updated documentation:
1. Re-run the documentation scraper
2. Review new features and examples
3. Update Quick Reference section with new patterns
