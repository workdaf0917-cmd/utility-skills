# Firecrawl - Api

**Pages:** 39

---

## TEST_API_KEY=

**URL:** llms-txt#test_api_key=

---

## Authenticated Scraping

**URL:** llms-txt#authenticated-scraping

**Contents:**
- Overview
- Setup
- Method 1: Cookie-Based Authentication
  - Step 1: Extract Cookies from DevTools
  - Step 2: Use Cookies with Firecrawl
- Best Practices
- Troubleshooting

Source: https://docs.firecrawl.dev/developer-guides/advanced-guides/authenticated-scraping

Learn how to scrape content behind authentication using cookies

<Warning>
  **Important:** Only use authenticated scraping on systems where you have explicit permission from both parties (yourself and the platform owner), such as internal, self-hosted tools or resources you fully control. Do not use authentication on platforms unless you are certain it abides by the site's Terms and Conditions and get written permission when in doubt. Using session cookies improperly can violate terms of service or laws; always confirm you are authorized to access protected content in this way.
</Warning>

The recommended approach for authenticated scraping is **cookie-based authentication**, where you:

1. Login manually to your application
2. Extract the session cookie from DevTools
3. Use the cookie with Firecrawl to access protected pages

<Note>
  **Cookie Expiration Times:**

* **Internal tools**: Often 7-30 days or longer
  * **Other tools**: Often hours or minutes

Internal tools typically have longer cookie lifespans, making this method ideal for recurring scraping tasks.
</Note>

<Steps>
  <Step title="Get API Key">
    Get your Firecrawl API key from [firecrawl.dev/app](https://firecrawl.dev/app)
  </Step>

<Step title="Install Dependencies">

<Note>
      **Node.js \< v20**: If you're using Node.js version 19 or earlier, you'll also need to install `dotenv`:

And import it with `import 'dotenv/config'` at the top of your file.
    </Note>
  </Step>

<Step title="Configure Environment">
    Create a `.env` file:

## Method 1: Cookie-Based Authentication

### Step 1: Extract Cookies from DevTools

<Note>
  **Demo Application**: You can practice with our demo app at [https://firecrawl-auth.vercel.app](https://firecrawl-auth.vercel.app)

* Email: `test@example.com`
  * Password: `password123`
</Note>

<Steps>
  <Step title="Login to Your Application">
    Navigate to [https://firecrawl-auth.vercel.app](https://firecrawl-auth.vercel.app) and login with the credentials above
  </Step>

<Step title="Open DevTools">
    Press `F12` or right-click → "Inspect"
  </Step>

<Step title="Navigate to Application Tab">
    Click the **Application** tab (Chrome) or **Storage** tab (Firefox)
  </Step>

<Step title="Find and Copy Cookie">
    1. Expand **Cookies** in the sidebar
    2. Click on your domain
    3. Find the `auth-token` cookie
    4. Double-click the **Value** and copy it

<img src="https://mintcdn.com/firecrawl/NR4iESBjjsDFYTef/images/guides/dev-tools-cookie.png?fit=max&auto=format&n=NR4iESBjjsDFYTef&q=85&s=8dea208fd9512430bce8f1063706b49c" alt="DevTools Cookies View" data-og-width="1992" width="1992" data-og-height="1226" height="1226" data-path="images/guides/dev-tools-cookie.png" data-optimize="true" data-opv="3" srcset="https://mintcdn.com/firecrawl/NR4iESBjjsDFYTef/images/guides/dev-tools-cookie.png?w=280&fit=max&auto=format&n=NR4iESBjjsDFYTef&q=85&s=7deb61ef88a1db102c4846ce75c2a68e 280w, https://mintcdn.com/firecrawl/NR4iESBjjsDFYTef/images/guides/dev-tools-cookie.png?w=560&fit=max&auto=format&n=NR4iESBjjsDFYTef&q=85&s=5d4ff7787fef1281daf2d33e7f994acb 560w, https://mintcdn.com/firecrawl/NR4iESBjjsDFYTef/images/guides/dev-tools-cookie.png?w=840&fit=max&auto=format&n=NR4iESBjjsDFYTef&q=85&s=190086435afa1689a222a5a60c088a22 840w, https://mintcdn.com/firecrawl/NR4iESBjjsDFYTef/images/guides/dev-tools-cookie.png?w=1100&fit=max&auto=format&n=NR4iESBjjsDFYTef&q=85&s=c716c9ebd526302c35ed2337a25ddcbb 1100w, https://mintcdn.com/firecrawl/NR4iESBjjsDFYTef/images/guides/dev-tools-cookie.png?w=1650&fit=max&auto=format&n=NR4iESBjjsDFYTef&q=85&s=6b13bbbbace05a5f2e31640949d63899 1650w, https://mintcdn.com/firecrawl/NR4iESBjjsDFYTef/images/guides/dev-tools-cookie.png?w=2500&fit=max&auto=format&n=NR4iESBjjsDFYTef&q=85&s=316b0b9e399cc8d86f228856ebd1d90a 2500w" />
  </Step>
</Steps>

For the demo app, the cookie looks like:

<Warning>
  **Important:** Cookies are sensitive credentials. Never share them publicly or commit them to version control. Treat them like passwords.
</Warning>

### Step 2: Use Cookies with Firecrawl

<CardGroup cols={2}>
  <Card title="Cookie Security" icon="lock">
    * Store cookies in environment variables
    * Never commit cookies to git
    * Rotate cookies regularly
    * Use `.gitignore` for `.env` files
  </Card>

<Card title="Cookie Expiration" icon="clock">
    * Check expiration times in DevTools
    * Set up alerts before expiration
    * Re-extract cookies when they expire
    * Consider using form-based auth for short-lived cookies
  </Card>

<Card title="Rate Limiting" icon="gauge">
    * Respect the application's rate limits
    * Add delays between requests
    * Monitor for 429 (Too Many Requests) errors
    * Use exponential backoff for retries
  </Card>

<Card title="Error Handling" icon="shield">
    * Check for 401/403 errors (expired cookies)
    * Validate response content
    * Log authentication failures
    * Have fallback authentication methods
  </Card>
</CardGroup>

<AccordionGroup>
  <Accordion title="Getting 401 Unauthorized Errors" icon="ban">
    **Possible causes:**

* Cookie has expired
    * Cookie was copied incorrectly
    * Application requires additional headers
    * Session was invalidated on the server

* Re-extract cookies from DevTools after a fresh login
    * Check if you need multiple cookies (session + CSRF token)
    * Verify the cookie domain matches your target URL
  </Accordion>

<Accordion title="Cookie Not Working" icon="cookie-bite">
    **Check these:**

* Is the cookie name correct?
    * Did you copy the entire cookie value?
    * Does the cookie have the correct domain?
    * Is there a `Path` restriction on the cookie?
    * Are there multiple cookies required?

**Pro tip:** Copy all cookies from DevTools and test with all of them, then remove one by one to find which are required.
  </Accordion>

<Accordion title="Session Expires Too Quickly" icon="hourglass">
    **For short-lived sessions:**

* Use form-based authentication instead
    * Automate the login process with actions
    * Set up a cron job to refresh cookies
    * Consider requesting longer session times from your internal tool's admin
  </Accordion>
</AccordionGroup>

<Note>
  **Cookie Lifespan for Internal Tools:** Many internal tools set cookies with 7-30 day expiration times, making them ideal for recurring scraping tasks. Check your cookie's `Expires` field in DevTools to see how long it's valid.
</Note>

**Examples:**

Example 1 (unknown):
```unknown
<Note>
      **Node.js \< v20**: If you're using Node.js version 19 or earlier, you'll also need to install `dotenv`:
```

Example 2 (unknown):
```unknown
And import it with `import 'dotenv/config'` at the top of your file.
    </Note>
  </Step>

  <Step title="Configure Environment">
    Create a `.env` file:
```

Example 3 (unknown):
```unknown
</Step>
</Steps>

***

## Method 1: Cookie-Based Authentication

### Step 1: Extract Cookies from DevTools

<Note>
  **Demo Application**: You can practice with our demo app at [https://firecrawl-auth.vercel.app](https://firecrawl-auth.vercel.app)

  * Email: `test@example.com`
  * Password: `password123`
</Note>

<Steps>
  <Step title="Login to Your Application">
    Navigate to [https://firecrawl-auth.vercel.app](https://firecrawl-auth.vercel.app) and login with the credentials above
  </Step>

  <Step title="Open DevTools">
    Press `F12` or right-click → "Inspect"
  </Step>

  <Step title="Navigate to Application Tab">
    Click the **Application** tab (Chrome) or **Storage** tab (Firefox)
  </Step>

  <Step title="Find and Copy Cookie">
    1. Expand **Cookies** in the sidebar
    2. Click on your domain
    3. Find the `auth-token` cookie
    4. Double-click the **Value** and copy it

    <img src="https://mintcdn.com/firecrawl/NR4iESBjjsDFYTef/images/guides/dev-tools-cookie.png?fit=max&auto=format&n=NR4iESBjjsDFYTef&q=85&s=8dea208fd9512430bce8f1063706b49c" alt="DevTools Cookies View" data-og-width="1992" width="1992" data-og-height="1226" height="1226" data-path="images/guides/dev-tools-cookie.png" data-optimize="true" data-opv="3" srcset="https://mintcdn.com/firecrawl/NR4iESBjjsDFYTef/images/guides/dev-tools-cookie.png?w=280&fit=max&auto=format&n=NR4iESBjjsDFYTef&q=85&s=7deb61ef88a1db102c4846ce75c2a68e 280w, https://mintcdn.com/firecrawl/NR4iESBjjsDFYTef/images/guides/dev-tools-cookie.png?w=560&fit=max&auto=format&n=NR4iESBjjsDFYTef&q=85&s=5d4ff7787fef1281daf2d33e7f994acb 560w, https://mintcdn.com/firecrawl/NR4iESBjjsDFYTef/images/guides/dev-tools-cookie.png?w=840&fit=max&auto=format&n=NR4iESBjjsDFYTef&q=85&s=190086435afa1689a222a5a60c088a22 840w, https://mintcdn.com/firecrawl/NR4iESBjjsDFYTef/images/guides/dev-tools-cookie.png?w=1100&fit=max&auto=format&n=NR4iESBjjsDFYTef&q=85&s=c716c9ebd526302c35ed2337a25ddcbb 1100w, https://mintcdn.com/firecrawl/NR4iESBjjsDFYTef/images/guides/dev-tools-cookie.png?w=1650&fit=max&auto=format&n=NR4iESBjjsDFYTef&q=85&s=6b13bbbbace05a5f2e31640949d63899 1650w, https://mintcdn.com/firecrawl/NR4iESBjjsDFYTef/images/guides/dev-tools-cookie.png?w=2500&fit=max&auto=format&n=NR4iESBjjsDFYTef&q=85&s=316b0b9e399cc8d86f228856ebd1d90a 2500w" />
  </Step>
</Steps>

For the demo app, the cookie looks like:
```

Example 4 (unknown):
```unknown
<Warning>
  **Important:** Cookies are sensitive credentials. Never share them publicly or commit them to version control. Treat them like passwords.
</Warning>

### Step 2: Use Cookies with Firecrawl
```

---

## Scrape

**URL:** llms-txt#scrape

**Contents:**
- Scraping a URL with Firecrawl
  - /scrape endpoint
  - Installation
  - Usage
  - Response
- Scrape Formats
- Extract brand identity
  - /scrape (with branding) endpoint
  - Response
  - Branding Profile Structure

Source: https://docs.firecrawl.dev/features/scrape

Turn any url into clean data

Firecrawl converts web pages into markdown, ideal for LLM applications.

* It manages complexities: proxies, caching, rate limits, js-blocked content
* Handles dynamic content: dynamic websites, js-rendered sites, PDFs, images
* Outputs clean markdown, structured data, screenshots or html.

For details, see the [Scrape Endpoint API Reference](https://docs.firecrawl.dev/api-reference/endpoint/scrape).

## Scraping a URL with Firecrawl

Used to scrape a URL and get its content.

For more details about the parameters, refer to the [API Reference](https://docs.firecrawl.dev/api-reference/endpoint/scrape).

SDKs will return the data object directly. cURL will return the payload exactly as shown below.

You can now choose what formats you want your output in. You can specify multiple output formats. Supported formats are:

* Markdown (`markdown`)
* Summary (`summary`)
* HTML (`html`)
* Raw HTML (`rawHtml`) (with no modifications)
* Screenshot (`screenshot`, with options like `fullPage`, `quality`, `viewport`)
* Links (`links`)
* JSON (`json`) - structured output
* Images (`images`) - extract all image URLs from the page
* Branding (`branding`) - extract brand identity and design system

Output keys will match the format you choose.

## Extract brand identity

### /scrape (with branding) endpoint

The branding format extracts comprehensive brand identity information from a webpage, including colors, fonts, typography, spacing, UI components, and more. This is useful for design system analysis, brand monitoring, or building tools that need to understand a website's visual identity.

The branding format returns a comprehensive `BrandingProfile` object with the following structure:

### Branding Profile Structure

The `branding` object contains the following properties:

* `colorScheme`: The detected color scheme (`"light"` or `"dark"`)
* `logo`: URL of the primary logo
* `colors`: Object containing brand colors:
  * `primary`, `secondary`, `accent`: Main brand colors
  * `background`, `textPrimary`, `textSecondary`: UI colors
  * `link`, `success`, `warning`, `error`: Semantic colors
* `fonts`: Array of font families used on the page
* `typography`: Detailed typography information:
  * `fontFamilies`: Primary, heading, and code font families
  * `fontSizes`: Size definitions for headings and body text
  * `fontWeights`: Weight definitions (light, regular, medium, bold)
  * `lineHeights`: Line height values for different text types
* `spacing`: Spacing and layout information:
  * `baseUnit`: Base spacing unit in pixels
  * `borderRadius`: Default border radius
  * `padding`, `margins`: Spacing values
* `components`: UI component styles:
  * `buttonPrimary`, `buttonSecondary`: Button styles
  * `input`: Input field styles
* `icons`: Icon style information
* `images`: Brand images (logo, favicon, og:image)
* `animations`: Animation and transition settings
* `layout`: Layout configuration (grid, header/footer heights)
* `personality`: Brand personality traits (tone, energy, target audience)

### Combining with other formats

You can combine the branding format with other formats to get comprehensive page data:

## Extract structured data

### /scrape (with json) endpoint

Used to extract structured data from scraped pages.

### Extracting without schema

You can now extract without a schema by just passing a `prompt` to the endpoint. The llm chooses the structure of the data.

### JSON format options

When using the `json` format, pass an object inside `formats` with the following parameters:

* `schema`: JSON Schema for the structured output.
* `prompt`: Optional prompt to help guide extraction when a schema is present or when you prefer light guidance.

## Interacting with the page with Actions

Firecrawl allows you to perform various actions on a web page before scraping its content. This is particularly useful for interacting with dynamic content, navigating through pages, or accessing content that requires user interaction.

Here is an example of how to use actions to navigate to google.com, search for Firecrawl, click on the first result, and take a screenshot.

It is important to almost always use the `wait` action before/after executing other actions to give enough time for the page to load.

<CodeGroup>
  
</CodeGroup>

For more details about the actions parameters, refer to the [API Reference](https://docs.firecrawl.dev/api-reference/endpoint/scrape).

## Location and Language

Specify country and preferred languages to get relevant content based on your target location and language preferences.

When you specify the location settings, Firecrawl will use an appropriate proxy if available and emulate the corresponding language and timezone settings. By default, the location is set to 'US' if not specified.

To use the location and language settings, include the `location` object in your request body with the following properties:

* `country`: ISO 3166-1 alpha-2 country code (e.g., 'US', 'AU', 'DE', 'JP'). Defaults to 'US'.
* `languages`: An array of preferred languages and locales for the request in order of priority. Defaults to the language of the specified location.

For more details about supported locations, refer to the [Proxies documentation](/features/proxies).

## Caching and maxAge

To make requests faster, Firecrawl serves results from cache by default when a recent copy is available.

* **Default freshness window**: `maxAge = 172800000` ms (2 days). If a cached page is newer than this, it’s returned instantly; otherwise, the page is scraped and then cached.
* **Performance**: This can speed up scrapes by up to 5x when data doesn’t need to be ultra-fresh.
* **Always fetch fresh**: Set `maxAge` to `0`.
* **Avoid storing**: Set `storeInCache` to `false` if you don’t want Firecrawl to cache/store results for this request.

Example (force fresh content):

Example (use a 10-minute cache window):

## Batch scraping multiple URLs

You can now batch scrape multiple URLs at the same time. It takes the starting URLs and optional parameters as arguments. The params argument allows you to specify additional options for the batch scrape job, such as the output formats.

It is very similar to how the `/crawl` endpoint works. It submits a batch scrape job and returns a job ID to check the status of the batch scrape.

The sdk provides 2 methods, synchronous and asynchronous. The synchronous method will return the results of the batch scrape job, while the asynchronous method will return a job ID that you can use to check the status of the batch scrape.

If you’re using the sync methods from the SDKs, it will return the results of the batch scrape job. Otherwise, it will return a job ID that you can use to check the status of the batch scrape.

You can then use the job ID to check the status of the batch scrape by calling the `/batch/scrape/{id}` endpoint. This endpoint is meant to be used while the job is still running or right after it has completed **as batch scrape jobs expire after 24 hours**.

For websites with advanced anti-bot protection, Firecrawl offers a stealth proxy mode that provides better success rates at scraping challenging sites.

Learn more about [Stealth Mode](/features/stealth-mode).

**Examples:**

Example 1 (unknown):
```unknown

```

Example 2 (unknown):
```unknown
</CodeGroup>

### Usage

<CodeGroup>
```

Example 3 (unknown):
```unknown

```

Example 4 (unknown):
```unknown

```

---

## Historical Token Usage

**URL:** llms-txt#historical-token-usage

Source: https://docs.firecrawl.dev/api-reference/endpoint/token-usage-historical

v2-openapi GET /team/token-usage/historical

Returns historical token usage on a month-by-month basis. The endpoint can also breaks usage down by API key optionally.

<Info>We've simplified billing so that Extract now uses credits, just like all of the other endpoints. Each credit is worth 15 tokens. Reported token usage now includes usage from all endpoints.</Info>

---

## Scraping Amazon

**URL:** llms-txt#scraping-amazon

**Contents:**
- Setup
- Overview
- Scrape with JSON Mode
- Search
- Scrape
- Map
- Crawl
- Batch Scrape

Source: https://docs.firecrawl.dev/developer-guides/common-sites/amazon

Extract product data, prices, and reviews from Amazon using Firecrawl

<Info>
  Amazon is one of the most scraped e-commerce sites. This guide shows you how to effectively extract product data, pricing, reviews, and search results using Firecrawl's powerful features.
</Info>

When scraping Amazon, you'll typically want to:

* Extract product information (title, price, availability)
* Get customer reviews and ratings
* Monitor price changes
* Search for products programmatically
* Track competitor listings

## Scrape with JSON Mode

Extract structured product data using Zod schemas.

Find products on Amazon.

Scrape a single Amazon product page.

Discover all available URLs on Amazon product or category pages. Note: Map returns URLs only, without content.

Crawl multiple pages from Amazon category or search results.

Scrape multiple Amazon product URLs simultaneously.

**Examples:**

Example 1 (unknown):
```unknown
## Overview

When scraping Amazon, you'll typically want to:

* Extract product information (title, price, availability)
* Get customer reviews and ratings
* Monitor price changes
* Search for products programmatically
* Track competitor listings

## Scrape with JSON Mode

Extract structured product data using Zod schemas.
```

Example 2 (unknown):
```unknown
## Search

Find products on Amazon.
```

Example 3 (unknown):
```unknown
## Scrape

Scrape a single Amazon product page.
```

Example 4 (unknown):
```unknown
## Map

Discover all available URLs on Amazon product or category pages. Note: Map returns URLs only, without content.
```

---

## Get Active Crawls

**URL:** llms-txt#get-active-crawls

Source: https://docs.firecrawl.dev/api-reference/endpoint/crawl-active

v2-openapi GET /crawl/active

---

## OPENAI_API_KEY=

**URL:** llms-txt#openai_api_key=

**Contents:**
- === Proxy ===

---

## Scraping GitHub

**URL:** llms-txt#scraping-github

**Contents:**
- Setup
- Scrape with JSON Mode
- Search
- Scrape
- Map
- Crawl
- Batch Scrape
- Batch Scrape with JSON Mode

Source: https://docs.firecrawl.dev/developer-guides/common-sites/github

Learn how to scrape GitHub using Firecrawl's core features

Learn how to use Firecrawl's core features to scrape GitHub repositories, issues, and documentation.

## Scrape with JSON Mode

Extract structured data from repositories using Zod schemas.

Find repositories, issues, or documentation on GitHub.

Scrape a single GitHub page - repository, issue, or file.

Discover all available URLs in a repository or documentation site. Note: Map returns URLs only, without content.

Crawl multiple pages from a repository or documentation.

Scrape multiple GitHub URLs simultaneously.

## Batch Scrape with JSON Mode

Extract structured data from multiple repositories at once.

**Examples:**

Example 1 (unknown):
```unknown
## Scrape with JSON Mode

Extract structured data from repositories using Zod schemas.
```

Example 2 (unknown):
```unknown
## Search

Find repositories, issues, or documentation on GitHub.
```

Example 3 (unknown):
```unknown
## Scrape

Scrape a single GitHub page - repository, issue, or file.
```

Example 4 (unknown):
```unknown
## Map

Discover all available URLs in a repository or documentation site. Note: Map returns URLs only, without content.
```

---

## POSTHOG_API_KEY=

**URL:** llms-txt#posthog_api_key=

---

## Get Crawl Errors

**URL:** llms-txt#get-crawl-errors

Source: https://docs.firecrawl.dev/api-reference/endpoint/crawl-get-errors

v2-openapi GET /crawl/{id}/errors

---

## Use if you've set up authentication and want to test with a real API key

**URL:** llms-txt#use-if-you've-set-up-authentication-and-want-to-test-with-a-real-api-key

---

## Faster Scraping

**URL:** llms-txt#faster-scraping

**Contents:**
- How It Works
- When to Use This
- Usage
- Common maxAge values
- Performance impact
- Important notes
- Faster crawling

Source: https://docs.firecrawl.dev/features/fast-scraping

Speed up your scrapes by 500% with the maxAge parameter

Firecrawl caches previously scraped pages and, by default, returns a recent copy when available.

* **Default freshness**: `maxAge = 172800000` ms (2 days). If the cached copy is newer than this, it’s returned instantly; otherwise, Firecrawl scrapes fresh and updates the cache.
* **Force fresh**: Set `maxAge: 0` to always scrape.
* **Skip caching**: Set `storeInCache: false` if you don’t want to store results for a request.

Get your results **up to 500% faster** when you don’t need the absolute freshest data. Control freshness via `maxAge`:

1. **Return instantly** if we have a recent version of the page
2. **Scrape fresh** only if our version is older than your specified age
3. **Save you time** - results come back in milliseconds instead of seconds

* Documentation, articles, product pages
* Bulk processing jobs
* Development and testing
* Building knowledge bases

* Real-time data (stock prices, live scores, breaking news)
* Frequently updated content
* Time-sensitive applications

Add `maxAge` to your scrape request. Values are in milliseconds (e.g., `3600000` = 1 hour).

## Common maxAge values

Here are some helpful reference values:

* **5 minutes**: `300000` - For semi-dynamic content
* **1 hour**: `3600000` - For content that updates hourly
* **1 day**: `86400000` - For daily-updated content
* **1 week**: `604800000` - For relatively static content

## Performance impact

With `maxAge` enabled:

* **500% faster response times** for recent content
* **Instant results** instead of waiting for fresh scrapes

* **Default**: `maxAge` is `172800000` (2 days)
* **Fresh when needed**: If our data is older than `maxAge`, we scrape fresh automatically
* **No stale data**: You'll never get data older than your specified `maxAge`

The same speed benefits apply when crawling multiple pages. Use `maxAge` within `scrapeOptions` to get cached results for pages we’ve seen recently.

When crawling with `maxAge`, each page in your crawl will benefit from the 500% speed improvement if we have recent cached data for that page.

Start using `maxAge` today for dramatically faster scrapes and crawls!

**Examples:**

Example 1 (unknown):
```unknown

```

Example 2 (unknown):
```unknown
</CodeGroup>

## Common maxAge values

Here are some helpful reference values:

* **5 minutes**: `300000` - For semi-dynamic content
* **1 hour**: `3600000` - For content that updates hourly
* **1 day**: `86400000` - For daily-updated content
* **1 week**: `604800000` - For relatively static content

## Performance impact

With `maxAge` enabled:

* **500% faster response times** for recent content
* **Instant results** instead of waiting for fresh scrapes

## Important notes

* **Default**: `maxAge` is `172800000` (2 days)
* **Fresh when needed**: If our data is older than `maxAge`, we scrape fresh automatically
* **No stale data**: You'll never get data older than your specified `maxAge`

## Faster crawling

The same speed benefits apply when crawling multiple pages. Use `maxAge` within `scrapeOptions` to get cached results for pages we’ve seen recently.

<CodeGroup>
```

Example 3 (unknown):
```unknown

```

Example 4 (unknown):
```unknown

```

---

## OLLAMA_BASE_URL=http://localhost:11434/api

**URL:** llms-txt#ollama_base_url=http://localhost:11434/api

---

## if you are going to use the [llm-extract feature](https://github.com/firecrawl/firecrawl/pull/586/), you should also export OPENAI_API_KEY=sk-______

**URL:** llms-txt#if-you-are-going-to-use-the-[llm-extract-feature](https://github.com/firecrawl/firecrawl/pull/586/),-you-should-also-export-openai_api_key=sk-______

**Contents:**
  - Terminal 3 - sending our first request.
  - Alternative: Using Docker Compose
- Tests:

curl  theme={null}
curl -X GET http://localhost:3002/test
curl  theme={null}
curl -X POST http://localhost:3002/v1/crawl \
    -H 'Content-Type: application/json' \
    -d '{
      "url": "https://mendable.ai"
    }'
bash  theme={null}
docker compose up
```

This will start Redis, the API server, and workers automatically in the correct configuration.

The best way to do this is run the test with `npm run test:snips`.

**Examples:**

Example 1 (unknown):
```unknown
This will start the workers who are responsible for processing crawl jobs.

### Terminal 3 - sending our first request.

Alright: now let’s send our first request.
```

Example 2 (unknown):
```unknown
This should return the response Hello, world!

If you’d like to test the crawl endpoint, you can run this
```

Example 3 (unknown):
```unknown
### Alternative: Using Docker Compose

For a simpler setup, you can use Docker Compose to run all services:

1. Prerequisites: Make sure you have Docker and Docker Compose installed
2. Copy the `.env.example` file to `.env` in the `/apps/api/` directory and configure as needed
3. From the root directory, run:
```

---

## SEARXNG_ENDPOINT=http://your.searxng.server

**URL:** llms-txt#searxng_endpoint=http://your.searxng.server

---

## LLAMAPARSE_API_KEY=

**URL:** llms-txt#llamaparse_api_key=

---

## Advanced Scraping Guide

**URL:** llms-txt#advanced-scraping-guide

**Contents:**
- Basic scraping with Firecrawl
- Scraping PDFs
- Scrape options
  - Formats (`formats`)
  - Full page content vs main content (`onlyMainContent`)
  - Include tags (`includeTags`)
  - Exclude tags (`excludeTags`)
  - Wait for page readiness (`waitFor`)
  - Freshness and cache (`maxAge`)
  - Request timeout (`timeout`)

Source: https://docs.firecrawl.dev/advanced-scraping-guide

Learn how to improve your Firecrawl scraping with advanced options.

This guide will walk you through the different endpoints of Firecrawl and how to use them fully with all its parameters.

## Basic scraping with Firecrawl

To scrape a single page and get clean markdown content, you can use the `/scrape` endpoint.

Firecrawl supports PDFs. Use the `parsers` option (e.g., `parsers: ["pdf"]`) when you want to ensure PDF parsing.

When using the `/scrape` endpoint, you can customize scraping with the options below.

### Formats (`formats`)

* **Type**: `array`
* **Strings**: `["markdown", "links", "html", "rawHtml", "summary", "images"]`
* **Object formats**:
  * JSON: `{ type: "json", prompt, schema }`
  * Screenshot: `{ type: "screenshot", fullPage?, quality?, viewport? }`
  * Change tracking: `{ type: "changeTracking", modes?, prompt?, schema?, tag? }` (requires `markdown`)
* **Default**: `["markdown"]`

### Full page content vs main content (`onlyMainContent`)

* **Type**: `boolean`
* **Description**: By default the scraper returns only the main content. Set to `false` to return full page content.
* **Default**: `true`

### Include tags (`includeTags`)

* **Type**: `array`
* **Description**: HTML tags/classes/ids to include in the scrape.

### Exclude tags (`excludeTags`)

* **Type**: `array`
* **Description**: HTML tags/classes/ids to exclude from the scrape.

### Wait for page readiness (`waitFor`)

* **Type**: `integer`
* **Description**: Milliseconds of extra wait time before scraping (use sparingly). This waiting time is in addition to Firecrawl's smart wait feature.
* **Default**: `0`

### Freshness and cache (`maxAge`)

* **Type**: `integer` (milliseconds)
* **Description**: If a cached version of the page is newer than `maxAge`, Firecrawl returns it instantly; otherwise it scrapes fresh and updates the cache. Set `0` to always fetch fresh.
* **Default**: `172800000` (2 days)

### Request timeout (`timeout`)

* **Type**: `integer`
* **Description**: Max duration in milliseconds before aborting.
* **Default**: `30000` (30 seconds)

### PDF parsing (`parsers`)

* **Type**: `array`
* **Description**: Control parsing behavior. To parse PDFs, set `parsers: ["pdf"]`.

### Actions (`actions`)

When using the /scrape endpoint, Firecrawl allows you to perform various actions on a web page before scraping its content. This is particularly useful for interacting with dynamic content, navigating through pages, or accessing content that requires user interaction.

* **Type**: `array`
* **Description**: Sequence of browser steps to run before scraping.
* **Supported actions**:
  * `wait` `{ milliseconds }`
  * `click` `{ selector }`
  * `write` `{ selector, text }`
  * `press` `{ key }`
  * `scroll` `{ direction: "up" | "down" }`
  * `scrape` `{ selector }` (scrape a sub-element)
  * `executeJavascript` `{ script }`
  * `pdf` (trigger PDF render in some flows)

In this example, the scraper will:

* Return the full page content as markdown.
* Include the markdown, raw HTML, HTML, links, and a screenshot in the response.
* Include only the HTML tags `<h1>`, `<p>`, `<a>`, and elements with the class `.main-content`, while excluding any elements with the IDs `#ad` and `#footer`.
* Wait for 1000 milliseconds (1 second) before scraping to allow the page to load.
* Set the maximum duration of the scrape request to 15000 milliseconds (15 seconds).
* Parse PDFs explicitly via `parsers: ["pdf"]`.

Here is the API Reference: [Scrape Endpoint Documentation](https://docs.firecrawl.dev/api-reference/endpoint/scrape)

## JSON extraction via formats

Use the JSON format object in `formats` to extract structured data in one pass:

Use the dedicated extract job API when you want asynchronous extraction with status polling.

## Crawling multiple pages

To crawl multiple pages, use the `/v2/crawl` endpoint.

Used to check the status of a crawl job and get its result.

#### Pagination/Next URL

If the content is larger than 10MB or if the crawl job is still running, the response may include a `next` parameter, a URL to the next page of results.

### Crawl prompt and params preview

You can provide a natural-language `prompt` to let Firecrawl derive crawl settings. Preview them first:

When using the `/v2/crawl` endpoint, you can customize the crawling behavior with:

* **Type**: `array`
* **Description**: Regex patterns to include.
* **Example**: `["^/blog/.*$", "^/docs/.*$"]`

* **Type**: `array`
* **Description**: Regex patterns to exclude.
* **Example**: `["^/admin/.*$", "^/private/.*$"]`

#### maxDiscoveryDepth

* **Type**: `integer`
* **Description**: Max discovery depth for finding new URLs.

* **Type**: `integer`
* **Description**: Max number of pages to crawl.
* **Default**: `10000`

#### crawlEntireDomain

* **Type**: `boolean`
* **Description**: Explore across siblings/parents to cover the entire domain.
* **Default**: `false`

#### allowExternalLinks

* **Type**: `boolean`
* **Description**: Follow links to external domains.
* **Default**: `false`

* **Type**: `boolean`
* **Description**: Follow subdomains of the main domain.
* **Default**: `false`

* **Type**: `number`
* **Description**: Delay in seconds between scrapes.
* **Default**: `undefined`

* **Type**: `object`
* **Description**: Options for the scraper (see Formats above).
* **Example**: `{ "formats": ["markdown", "links", {"type": "screenshot", "fullPage": true}], "includeTags": ["h1", "p", "a", ".main-content"], "excludeTags": ["#ad", "#footer"], "onlyMainContent": false, "waitFor": 1000, "timeout": 15000}`
* **Defaults**: `formats: ["markdown"]`, caching enabled by default (maxAge \~ 2 days)

## Mapping website links

The `/v2/map` endpoint identifies URLs related to a given website.

* **Type**: `string`
* **Description**: Filter links containing text.

* **Type**: `integer`
* **Description**: Maximum number of links to return.
* **Default**: `100`

* **Type**: `"only" | "include" | "skip"`
* **Description**: Control sitemap usage during mapping.
* **Default**: `"include"`

#### includeSubdomains

* **Type**: `boolean`
* **Description**: Include subdomains of the website.
* **Default**: `true`

Here is the API Reference for it: [Map Endpoint Documentation](https://docs.firecrawl.dev/api-reference/endpoint/map)

**Examples:**

Example 1 (unknown):
```unknown

```

Example 2 (unknown):
```unknown

```

Example 3 (unknown):
```unknown
</CodeGroup>

## Scraping PDFs

Firecrawl supports PDFs. Use the `parsers` option (e.g., `parsers: ["pdf"]`) when you want to ensure PDF parsing.

## Scrape options

When using the `/scrape` endpoint, you can customize scraping with the options below.

### Formats (`formats`)

* **Type**: `array`
* **Strings**: `["markdown", "links", "html", "rawHtml", "summary", "images"]`
* **Object formats**:
  * JSON: `{ type: "json", prompt, schema }`
  * Screenshot: `{ type: "screenshot", fullPage?, quality?, viewport? }`
  * Change tracking: `{ type: "changeTracking", modes?, prompt?, schema?, tag? }` (requires `markdown`)
* **Default**: `["markdown"]`

### Full page content vs main content (`onlyMainContent`)

* **Type**: `boolean`
* **Description**: By default the scraper returns only the main content. Set to `false` to return full page content.
* **Default**: `true`

### Include tags (`includeTags`)

* **Type**: `array`
* **Description**: HTML tags/classes/ids to include in the scrape.

### Exclude tags (`excludeTags`)

* **Type**: `array`
* **Description**: HTML tags/classes/ids to exclude from the scrape.

### Wait for page readiness (`waitFor`)

* **Type**: `integer`
* **Description**: Milliseconds of extra wait time before scraping (use sparingly). This waiting time is in addition to Firecrawl's smart wait feature.
* **Default**: `0`

### Freshness and cache (`maxAge`)

* **Type**: `integer` (milliseconds)
* **Description**: If a cached version of the page is newer than `maxAge`, Firecrawl returns it instantly; otherwise it scrapes fresh and updates the cache. Set `0` to always fetch fresh.
* **Default**: `172800000` (2 days)

### Request timeout (`timeout`)

* **Type**: `integer`
* **Description**: Max duration in milliseconds before aborting.
* **Default**: `30000` (30 seconds)

### PDF parsing (`parsers`)

* **Type**: `array`
* **Description**: Control parsing behavior. To parse PDFs, set `parsers: ["pdf"]`.

### Actions (`actions`)

When using the /scrape endpoint, Firecrawl allows you to perform various actions on a web page before scraping its content. This is particularly useful for interacting with dynamic content, navigating through pages, or accessing content that requires user interaction.

* **Type**: `array`
* **Description**: Sequence of browser steps to run before scraping.
* **Supported actions**:
  * `wait` `{ milliseconds }`
  * `click` `{ selector }`
  * `write` `{ selector, text }`
  * `press` `{ key }`
  * `scroll` `{ direction: "up" | "down" }`
  * `scrape` `{ selector }` (scrape a sub-element)
  * `executeJavascript` `{ script }`
  * `pdf` (trigger PDF render in some flows)

<CodeGroup>
```

Example 4 (unknown):
```unknown

```

---

## Crawl Params Preview

**URL:** llms-txt#crawl-params-preview

**Contents:**
- What's New in v2
  - Crawl Params Preview
  - Response

Source: https://docs.firecrawl.dev/api-reference/endpoint/crawl-params-preview

v2-openapi POST /crawl/params-preview

### Crawl Params Preview

**Examples:**

Example 1 (unknown):
```unknown
### Response
```

---

## Token Usage

**URL:** llms-txt#token-usage

Source: https://docs.firecrawl.dev/api-reference/endpoint/token-usage

v2-openapi GET /team/token-usage

<Info>We've simplified billing so that Extract now uses credits, just like all of the other endpoints. Each credit is worth 15 tokens. Reported token usage now includes usage from all endpoints.</Info>

---

## Scraping Etsy

**URL:** llms-txt#scraping-etsy

**Contents:**
- Setup
- Overview
- Scrape with JSON Mode
- Search
- Scrape
- Map
- Crawl
- Batch Scrape

Source: https://docs.firecrawl.dev/developer-guides/common-sites/etsy

Extract handmade products, shop data, and pricing from Etsy marketplace

<Info>
  Etsy is a global marketplace for unique and creative goods. This guide shows you how to extract product listings, shop information, reviews, and trending items using Firecrawl.
</Info>

When scraping Etsy, you'll typically want to:

* Extract product listings and variations
* Get shop information and ratings
* Monitor trending items and categories
* Track pricing and sales data
* Extract customer reviews

## Scrape with JSON Mode

Extract structured listing data using Zod schemas.

Find products on Etsy marketplace.

Scrape a single Etsy product listing.

Discover all available URLs in an Etsy shop or category. Note: Map returns URLs only, without content.

Crawl multiple pages from Etsy shop or category.

Scrape multiple Etsy listing URLs simultaneously.

**Examples:**

Example 1 (unknown):
```unknown
## Overview

When scraping Etsy, you'll typically want to:

* Extract product listings and variations
* Get shop information and ratings
* Monitor trending items and categories
* Track pricing and sales data
* Extract customer reviews

## Scrape with JSON Mode

Extract structured listing data using Zod schemas.
```

Example 2 (unknown):
```unknown
## Search

Find products on Etsy marketplace.
```

Example 3 (unknown):
```unknown
## Scrape

Scrape a single Etsy product listing.
```

Example 4 (unknown):
```unknown
## Map

Discover all available URLs in an Etsy shop or category. Note: Map returns URLs only, without content.
```

---

## Experimental: Use any OpenAI-compatible API

**URL:** llms-txt#experimental:-use-any-openai-compatible-api

---

## Scraping Wikipedia

**URL:** llms-txt#scraping-wikipedia

**Contents:**
- Setup
- Use Cases
- Scrape with JSON Mode
- Search
- Scrape
- Map
- Crawl
- Batch Scrape

Source: https://docs.firecrawl.dev/developer-guides/common-sites/wikipedia

Extract articles, infoboxes, and build knowledge graphs from Wikipedia

Learn how to effectively scrape Wikipedia for research, knowledge extraction, and building AI applications.

* Research automation and fact-checking
* Building knowledge graphs
* Multi-language content extraction
* Educational content aggregation
* Entity information extraction

## Scrape with JSON Mode

Extract structured data from Wikipedia articles using Zod schemas.

Find articles on Wikipedia.

Scrape a single Wikipedia article.

Discover all available URLs in a Wikipedia portal or category. Note: Map returns URLs only, without content.

Crawl multiple pages from Wikipedia documentation or categories.

Scrape multiple Wikipedia URLs simultaneously.

**Examples:**

Example 1 (unknown):
```unknown
## Use Cases

* Research automation and fact-checking
* Building knowledge graphs
* Multi-language content extraction
* Educational content aggregation
* Entity information extraction

## Scrape with JSON Mode

Extract structured data from Wikipedia articles using Zod schemas.
```

Example 2 (unknown):
```unknown
## Search

Find articles on Wikipedia.
```

Example 3 (unknown):
```unknown
## Scrape

Scrape a single Wikipedia article.
```

Example 4 (unknown):
```unknown
## Map

Discover all available URLs in a Wikipedia portal or category. Note: Map returns URLs only, without content.
```

---

## Get Extract Status

**URL:** llms-txt#get-extract-status

Source: https://docs.firecrawl.dev/api-reference/endpoint/extract-get

v2-openapi GET /extract/{id}

---

## Queue Status

**URL:** llms-txt#queue-status

Source: https://docs.firecrawl.dev/api-reference/endpoint/queue-status

v2-openapi GET /team/queue-status

Metrics about your team's scrape queue.

---

## Event Types

**URL:** llms-txt#event-types

**Contents:**
- Event Structure
  - Common Fields
- Crawl Events
  - `crawl.started`
  - `crawl.page`
  - `crawl.completed`
- Batch Scrape Events
  - `batch_scrape.started`
  - `batch_scrape.page`
  - `batch_scrape.completed`

Source: https://docs.firecrawl.dev/webhooks/events

Complete reference of all webhook events and when they trigger

This page covers all the different types of webhook events that Firecrawl can send to your endpoint. Each event type corresponds to a different stage in your scraping operations.

All webhook events follow this basic structure:

| Field      | Type    | Description                                       |
| ---------- | ------- | ------------------------------------------------- |
| `success`  | boolean | Whether the operation was successful              |
| `type`     | string  | Event type identifier                             |
| `id`       | string  | Unique identifier for the job                     |
| `data`     | array   | Event-specific data (varies by event type)        |
| `metadata` | object  | Custom metadata from your webhook configuration   |
| `error`    | string  | Error message (present when `success` is `false`) |

Multi-page crawling operations that follow links.

Sent when a crawl operation begins.

Sent for each individual page that gets scraped during a crawl.

<Note>
  This is the most frequent event during crawls. You'll receive one `crawl.page`
  event for every page successfully scraped.
</Note>

### `crawl.completed`

Sent when the entire crawl operation finishes successfully.

## Batch Scrape Events

Operations that scrape multiple specific URLs.

### `batch_scrape.started`

Sent when a batch scrape operation begins.

### `batch_scrape.page`

Sent for each individual URL that gets scraped in the batch.

<Note>
  This is the most frequent event during batch scrapes. You'll receive one
  `batch_scrape.page` event for every URL successfully scraped.
</Note>

### `batch_scrape.completed`

Sent when the entire batch scrape operation finishes.

LLM-powered data extraction operations.

### `extract.started`

Sent when an extract operation begins.

### `extract.completed`

Sent when an extract operation finishes successfully.

Sent when an extract operation encounters an error.

You can control which events you receive by specifying an `events` array in your webhook configuration:

**Examples:**

Example 1 (unknown):
```unknown
### Common Fields

| Field      | Type    | Description                                       |
| ---------- | ------- | ------------------------------------------------- |
| `success`  | boolean | Whether the operation was successful              |
| `type`     | string  | Event type identifier                             |
| `id`       | string  | Unique identifier for the job                     |
| `data`     | array   | Event-specific data (varies by event type)        |
| `metadata` | object  | Custom metadata from your webhook configuration   |
| `error`    | string  | Error message (present when `success` is `false`) |

## Crawl Events

Multi-page crawling operations that follow links.

### `crawl.started`

Sent when a crawl operation begins.
```

Example 2 (unknown):
```unknown
### `crawl.page`

Sent for each individual page that gets scraped during a crawl.
```

Example 3 (unknown):
```unknown
<Note>
  This is the most frequent event during crawls. You'll receive one `crawl.page`
  event for every page successfully scraped.
</Note>

### `crawl.completed`

Sent when the entire crawl operation finishes successfully.
```

Example 4 (unknown):
```unknown
## Batch Scrape Events

Operations that scrape multiple specific URLs.

### `batch_scrape.started`

Sent when a batch scrape operation begins.
```

---

## Cancel Crawl

**URL:** llms-txt#cancel-crawl

Source: https://docs.firecrawl.dev/api-reference/endpoint/crawl-delete

v2-openapi DELETE /crawl/{id}

---

## Credit Usage

**URL:** llms-txt#credit-usage

Source: https://docs.firecrawl.dev/api-reference/endpoint/credit-usage

v2-openapi GET /team/credit-usage

---

## Note: PORT is used by both the main API server and worker liveness check endpoint

**URL:** llms-txt#note:-port-is-used-by-both-the-main-api-server-and-worker-liveness-check-endpoint

---

## Get Batch Scrape Status

**URL:** llms-txt#get-batch-scrape-status

Source: https://docs.firecrawl.dev/api-reference/endpoint/batch-scrape-get

v2-openapi GET /batch/scrape/{id}

---

## cd apps/api # to make sure you're in the right folder

**URL:** llms-txt#cd-apps/api-#-to-make-sure-you're-in-the-right-folder

**Contents:**
  - Running the project
  - Terminal 1 - setting up redis
  - Terminal 2 - setting up the service

pnpm install # make sure you have pnpm version 9+!
bash  theme={null}
redis-server
bash  theme={null}
pnpm start

**Examples:**

Example 1 (unknown):
```unknown
### Running the project

You're going to need to open 3 terminals.

### Terminal 1 - setting up redis

Run the command anywhere within your project
```

Example 2 (unknown):
```unknown
### Terminal 2 - setting up the service

Now, navigate to the apps/api/ directory and run:
```

---

## Get Batch Scrape Errors

**URL:** llms-txt#get-batch-scrape-errors

Source: https://docs.firecrawl.dev/api-reference/endpoint/batch-scrape-get-errors

v2-openapi GET /batch/scrape/{id}/errors

---

## Required for cloud API

**URL:** llms-txt#required-for-cloud-api

export FIRECRAWL_API_KEY=your-api-key

---

## Get Crawl Status

**URL:** llms-txt#get-crawl-status

Source: https://docs.firecrawl.dev/api-reference/endpoint/crawl-get

v2-openapi GET /crawl/{id}

---

## Provide your OpenAI API key here to enable AI features

**URL:** llms-txt#provide-your-openai-api-key-here-to-enable-ai-features

---

## Cancel Batch Scrape

**URL:** llms-txt#cancel-batch-scrape

Source: https://docs.firecrawl.dev/api-reference/endpoint/batch-scrape-delete

v2-openapi DELETE /batch/scrape/{id}

---

## Historical Credit Usage

**URL:** llms-txt#historical-credit-usage

Source: https://docs.firecrawl.dev/api-reference/endpoint/credit-usage-historical

v2-openapi GET /team/credit-usage/historical

Returns historical credit usage on a month-by-month basis. The endpoint can also breaks usage down by API key optionally.

---

## Firecrawl + Zapier

**URL:** llms-txt#firecrawl-+-zapier

**Contents:**
- Official Blog Post
- Popular Integrations
- Firecrawl Actions
- Quick Reference
- Industry Use Cases
- Zapier vs n8n

Source: https://docs.firecrawl.dev/developer-guides/workflow-automation/zapier

Official tutorials and Zapier integration templates for Firecrawl + Zapier automation

<Note>
  **Official Zapier Integration:** [zapier.com/apps/firecrawl/integrations](https://zapier.com/apps/firecrawl/integrations)

Connect with 8,000+ apps • No-code automation • Pre-built Zap templates • Cloud-based
</Note>

## Official Blog Post

<Card title="How Zapier uses Firecrawl" icon="rocket" href="https://www.firecrawl.dev/blog/how-zapier-uses-firecrawl-to-power-chatbots">
  Real-world case study: How Zapier integrated Firecrawl into Zapier Chatbots in a single afternoon.
</Card>

## Popular Integrations

<AccordionGroup>
  <Accordion title="Data Storage & Databases" icon="database">
    ### Google Sheets

→ [View Integration](https://zapier.com/apps/google-sheets/integrations/firecrawl)

Track competitor data, centralize marketing insights, and automate data collection.

**Best For:** Business owners, marketing teams

→ [View Integration](https://zapier.com/apps/airtable/integrations/firecrawl)

Build lead generation databases and content aggregation systems with structured storage.

**Best For:** Sales teams, project managers

→ [View Integration](https://zapier.com/apps/zapier-tables/integrations/firecrawl)

No-code database automation for employee onboarding and centralized lead management.

**Best For:** HR teams, operations
  </Accordion>

<Accordion title="Communication & Notifications" icon="bell">
    ### Slack

→ [View Integration](https://zapier.com/apps/slack/integrations/firecrawl)

Get website change notifications, competitor monitoring alerts, and market intelligence updates.

**Best For:** Marketing teams, product managers

→ [View Integration](https://zapier.com/apps/telegram/integrations/firecrawl)

Instant price alerts, breaking news notifications, and real-time monitoring.

**Best For:** Traders, news enthusiasts
  </Accordion>

<Accordion title="CRM & Sales" icon="briefcase">
    ### HubSpot

→ [View Integration](https://zapier.com/apps/hubspot/integrations/firecrawl)

Contact enrichment, lead scoring with web data, and marketing automation.

**Best For:** Marketing ops, sales ops

→ [View Integration](https://zapier.com/apps/pipedrive/integrations/firecrawl)

Lead enrichment from websites and competitor intelligence tracking.

**Best For:** Sales teams, account executives

→ [View Integration](https://zapier.com/apps/attio/integrations/firecrawl)

Modern CRM data enrichment and relationship intelligence.

**Best For:** Modern sales teams
  </Accordion>

<Accordion title="Productivity & Documentation" icon="file-lines">
    ### Google Docs

→ [View Integration](https://zapier.com/apps/google-docs/integrations/firecrawl)

Automated report generation, research documentation, and content aggregation.

**Best For:** Researchers, content creators

→ [View Integration](https://zapier.com/apps/notion/integrations/firecrawl)

Knowledge base updates, research library building, and content curation.

**Best For:** Product teams, researchers
  </Accordion>

<Accordion title="Zapier Native Tools" icon="zap">
    ### Schedule by Zapier

→ [View Integration](https://zapier.com/apps/schedule/integrations/firecrawl)

Run hourly, daily, weekly, or monthly scraping automatically.

### Zapier Interfaces

→ [View Integration](https://zapier.com/apps/interfaces/integrations/firecrawl)

Build custom internal tools with form-based scraping and team dashboards.

**Best For:** Operations teams

→ [View Integration](https://zapier.com/apps/zapier-chatbots/integrations/firecrawl)

AI chatbots with live web knowledge for customer support and lead generation.

<Info>Official Zapier product uses Firecrawl internally</Info>
  </Accordion>
</AccordionGroup>

| Action                      | Use Case                                  |
| --------------------------- | ----------------------------------------- |
| **Scrape URL**              | Quick single-page data capture            |
| **Crawl Website**           | Full site scraping with multiple pages    |
| **Extract Structured Data** | AI-powered extraction with custom schemas |
| **Search Web**              | Research automation with search + scrape  |
| **Map Website**             | SEO analysis and site structure mapping   |

<CardGroup cols={2}>
  <Card title="Getting Started" icon="play">
    1. Sign up at [firecrawl.dev](https://firecrawl.dev)
    2. Get your API key
    3. Create a Zap in Zapier
    4. Connect Firecrawl with your API key
    5. Choose your workflow and activate
  </Card>

<Card title="Best Practices" icon="lightbulb">
    * Use `/Scrape URL` for single pages (faster)
    * Schedule strategically (hourly/daily/weekly)
    * Test in Firecrawl playground first
    * Add error handling for failed scrapes
    * Use filters to prevent unnecessary runs
  </Card>
</CardGroup>

## Industry Use Cases

<AccordionGroup>
  <Accordion title="E-commerce" icon="cart-shopping">
    * Price monitoring across competitors
    * Product availability tracking
    * Review aggregation
  </Accordion>

<Accordion title="Real Estate" icon="house">
    * Listing aggregation
    * Market trend analysis
    * Property data collection
  </Accordion>

<Accordion title="Marketing" icon="bullhorn">
    * Competitor content tracking
    * SEO monitoring
    * Backlink analysis
  </Accordion>

<Accordion title="Finance" icon="chart-line">
    * Market data collection
    * News aggregation
    * Regulatory filing monitoring
  </Accordion>

<Accordion title="Recruitment" icon="user-tie">
    * Job posting aggregation
    * Company research automation
    * Candidate information enrichment
  </Accordion>
</AccordionGroup>

| Feature          | Zapier                                | n8n                      |
| ---------------- | ------------------------------------- | ------------------------ |
| **Setup**        | No-code, cloud-based                  | Self-hosted or cloud     |
| **Pricing**      | Per-task pricing                      | Flat monthly             |
| **Integrations** | 8,000+ apps                           | 400+ integrations        |
| **Best For**     | Quick automation, non-technical users | Custom logic, developers |

<Tip>
  **Pro Tip:** Start with Zapier's pre-built templates and customize as needed. Perfect for quick, no-code automation!
</Tip>

---

## By default, the /search API will use Google search.

**URL:** llms-txt#by-default,-the-/search-api-will-use-google-search.

---

## Batch Scrape

**URL:** llms-txt#batch-scrape

**Contents:**
- Batch scraping multiple URLs
  - How it works
  - Usage
  - Response
- Batch scrape with structured extraction
  - Response
- Batch scrape with webhooks
  - Quick Reference

Source: https://docs.firecrawl.dev/features/batch-scrape

Batch scrape multiple URLs

## Batch scraping multiple URLs

You can now batch scrape multiple URLs at the same time. It takes the starting URLs and optional parameters as arguments. The params argument allows you to specify additional options for the batch scrape job, such as the output formats.

It is very similar to how the `/crawl` endpoint works. You can either start the batch and wait for completion, or start it and handle completion yourself.

* `batchScrape` (JS) / `batch_scrape` (Python): starts a batch job and waits for it to complete, returning the results.
* `startBatchScrape` (JS) / `start_batch_scrape` (Python): starts a batch job and returns the job ID so you can poll or use webhooks.

Calling `batchScrape`/`batch_scrape` returns the full results when the batch completes.

Calling `startBatchScrape`/`start_batch_scrape` returns
a job ID you can track via `getBatchScrapeStatus`/`get_batch_scrape_status`, using
the API endpoint `/batch/scrape/{id}`, or webhooks. This endpoint is intended for
in-progress checks or immediately after completion, **as batch jobs expire after
24 hours**.

## Batch scrape with structured extraction

You can also use the batch scrape endpoint to extract structured data from the pages. This is useful if you want to get the same structured data from a list of URLs.

`batchScrape`/`batch_scrape` returns full results:

`startBatchScrape`/`start_batch_scrape` returns a job ID:

## Batch scrape with webhooks

You can configure webhooks to receive real-time notifications as each URL in your batch is scraped. This allows you to process results immediately instead of waiting for the entire batch to complete.

For comprehensive webhook documentation including event types, payload structure, and implementation examples, see the [Webhooks documentation](/webhooks/overview).

* `batch_scrape.started` - When the batch scrape begins
* `batch_scrape.page` - For each URL successfully scraped
* `batch_scrape.completed` - When all URLs are processed
* `batch_scrape.failed` - If the batch scrape encounters an error

<Note>
  For detailed webhook configuration, security best practices, and
  troubleshooting, visit the [Webhooks documentation](/webhooks/overview).
</Note>

**Examples:**

Example 1 (unknown):
```unknown

```

Example 2 (unknown):
```unknown

```

Example 3 (unknown):
```unknown
</CodeGroup>

### Response

Calling `batchScrape`/`batch_scrape` returns the full results when the batch completes.
```

Example 4 (unknown):
```unknown
Calling `startBatchScrape`/`start_batch_scrape` returns
a job ID you can track via `getBatchScrapeStatus`/`get_batch_scrape_status`, using
the API endpoint `/batch/scrape/{id}`, or webhooks. This endpoint is intended for
in-progress checks or immediately after completion, **as batch jobs expire after
24 hours**.
```

---
