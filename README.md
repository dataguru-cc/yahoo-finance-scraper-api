# Yahoo Finance Scraper API

Scrape Yahoo Finance with a JSON API. This repo has working Python examples for DataGuru's Yahoo Finance scraper APIs: Yahoo Finance Equity & ETF Quote, Yahoo Finance Financial Statements and Yahoo Finance Valuation & Fundamentals.

[DataGuru](https://dataguru.cc) runs the scraping, proxies, retries and parsing, and returns clean JSON. You pay only for successful requests, from $0.0022 per request, out of a prepaid balance: no subscription. New accounts get $1.00 of free credit.

## Yahoo Finance APIs

| API | What it returns | Price | Page |
| --- | --- | --- | --- |
| [Yahoo Finance Equity & ETF Quote](#yahoo-finance-equity-etf-quote) | Scrape equity and ETF quote data from Yahoo Finance including real-time price, change, bid/ask, ranges, volume, and exchange. | $0.0022 | [https://dataguru.cc/apis/yahoo-finance-equity-etf/](https://dataguru.cc/apis/yahoo-finance-equity-etf/) |
| [Yahoo Finance Financial Statements](#yahoo-finance-financial-statements) | Scrape income statement, balance sheet, and cash flow statement metrics from Yahoo Finance. | $0.0022 | [https://dataguru.cc/apis/yahoo-finance-financials/](https://dataguru.cc/apis/yahoo-finance-financials/) |
| [Yahoo Finance Valuation & Fundamentals](#yahoo-finance-valuation-fundamentals) | Scrape valuation and fundamental metrics from Yahoo Finance including market cap, trailing/forward P/E, EPS, dividend yield, ex-dividend date, target estimate, and beta. | $0.0022 | [https://dataguru.cc/apis/yahoo-finance-valuation/](https://dataguru.cc/apis/yahoo-finance-valuation/) |

## Quick start

1. Create a free account and an API key at [dashboard.dataguru.cc](https://dashboard.dataguru.cc).
2. Install and run:

```bash
git clone https://github.com/dataguru-cc/yahoo-finance-scraper-api.git
cd yahoo-finance-scraper-api
pip install -r requirements.txt
export DATAGURU_API_KEY="your key"
python examples/sdk_example.py yahoo-finance-equity-etf
```

## Examples

Every example covers all 3 Yahoo Finance APIs. Pass an API name to run just one; with no name each script runs them all, and each call is billed at the price above.

| File | Style | Run |
| --- | --- | --- |
| [`examples/sdk_example.py`](examples/sdk_example.py) | [DataGuru Python SDK](https://github.com/dataguru-cc/dataguru-python) (`pip install dataguru-sdk`), one function per API, saves JSON to `output/` | `python examples/sdk_example.py` |
| [`examples/requests_example.py`](examples/requests_example.py) | Plain `requests`, synchronous | `python examples/requests_example.py` |
| [`examples/async_example.py`](examples/async_example.py) | `asyncio` + `httpx`, concurrent with a limit | `python examples/async_example.py` |
| [`examples/scrapy_spider.py`](examples/scrapy_spider.py) | Scrapy spider, items to JSON/CSV | `scrapy runspider examples/scrapy_spider.py -O yahoo-finance.json` |

All requests use the header `Authorization: Api-Key YOUR_API_KEY`. Errors return `{"success": false, "error": {"code", "message", "request_id"}}`, with HTTP 402 when the balance runs out and 429 (with `Retry-After`) when rate limited. Failed requests are not charged.

## API reference

### Yahoo Finance Equity & ETF Quote

Scrape equity and ETF quote data from Yahoo Finance including real-time price, change, bid/ask, ranges, volume, and exchange.

- Endpoint: `POST https://api.dataguru.cc/api/v1/yahoo-finance/equity-etf`
- Price: $0.0022 per successful request ($2.20 per 1,000)
- Rate limit: 60 requests/minute
- Page and live playground: https://dataguru.cc/apis/yahoo-finance-equity-etf/
- Documentation: https://dataguru.cc/documentation/yahoo-finance-equity-etf/

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `geolocation` | string | no | Country the request is made from, as a two-letter code, e.g. US Default: `US`. |
| `target` | string | yes | Ticker symbol or Yahoo Finance quote URL, e.g. AAPL or SPY |

**Response fields:** `equity_and_etf_data`, `extended_hours`, `additional_quote_statistics`, `company_overview`, `performance_overview`, `analyst_price_targets`, `people_also_watch`, `error`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/yahoo-finance/equity-etf" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"target": "AAPL"}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "equity_and_etf_data": {
    "ticker_symbol": "string",
    "company_name": "string",
    "exchange": "string",
    "real_time_price": 0.0,
    "change_points": 0.0,
    "change_percentage": 0.0,
    "previous_close": 0.0,
    "open": 0.0,
    "bid_ask": {
      "bid": 0.0,
      "ask": 0.0,
      "bid_size": 0,
      "ask_size": 0
    },
    "days_range": {
      "low": 0.0,
      "high": 0.0
    },
    "fifty_two_week_range": {
      "low": 0.0,
      "high": 0.0
    },
    "volume": 0,
    "average_volume": 0,
    "currency": "USD"
  },
  "extended_hours": {
    "session": "string",
    "price": 0.0,
    "change_points": 0.0,
    "change_percentage": 0.0
  },
  "additional_quote_statistics": {},
  "company_overview": {
    "description": "string",
    "website": "string",
    "full_time_employees": 0,
    "fiscal_year_ends": "string",
    "sector": "string",
    "industry": "string",
    "fund_family": "string",
    "fund_category": "string",
    "net_assets": 0,
    "inception_date": "2026-01-01T12:00:00Z"
  },
  "performance_overview": {},
  "analyst_price_targets": {
    "low": 0.0,
    "average": 0.0,
    "current": 0.0,
    "high": 0.0
  },
  "people_also_watch": [
    {
      "ticker_symbol": "string",
      "company_name": "string",
      "price": 0.0,
      "change_percentage": 0.0
    }
  ],
  "error": "string",
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Yahoo Finance Equity & ETF Quote",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

### Yahoo Finance Financial Statements

Scrape income statement, balance sheet, and cash flow statement metrics from Yahoo Finance.

- Endpoint: `POST https://api.dataguru.cc/api/v1/yahoo-finance/financials`
- Price: $0.0022 per successful request ($2.20 per 1,000)
- Rate limit: 60 requests/minute
- Page and live playground: https://dataguru.cc/apis/yahoo-finance-financials/
- Documentation: https://dataguru.cc/documentation/yahoo-finance-financials/

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `geolocation` | string | no | Country the request is made from, as a two-letter code, e.g. US Default: `US`. |
| `period` | string | no | Optional fiscal period (e.g. FY2025, TTM); defaults to latest annual period |
| `target` | string | yes | Ticker symbol or Yahoo Finance quote URL, e.g. AAPL |

**Response fields:** `financial_statements`, `available_periods`, `all_periods`, `error`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/yahoo-finance/financials" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"target": "AAPL"}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "financial_statements": {
    "period": "string",
    "income_statement": {
      "revenue": 0,
      "operating_income": 0,
      "net_income": 0
    },
    "balance_sheet": {
      "cash": 0,
      "total_debt": 0,
      "total_assets": 0
    },
    "cash_flow_statement": {
      "operating_cash_flow": 0,
      "capital_expenditures": 0,
      "free_cash_flow": 0
    }
  },
  "available_periods": [
    "string"
  ],
  "all_periods": {
    "income_statement": {},
    "balance_sheet": {},
    "cash_flow_statement": {}
  },
  "error": "string",
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Yahoo Finance Financial Statements",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

### Yahoo Finance Valuation & Fundamentals

Scrape valuation and fundamental metrics from Yahoo Finance including market cap, trailing/forward P/E, EPS, dividend yield, ex-dividend date, target estimate, and beta.

- Endpoint: `POST https://api.dataguru.cc/api/v1/yahoo-finance/valuation`
- Price: $0.0022 per successful request ($2.20 per 1,000)
- Rate limit: 60 requests/minute
- Page and live playground: https://dataguru.cc/apis/yahoo-finance-valuation/
- Documentation: https://dataguru.cc/documentation/yahoo-finance-valuation/

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `geolocation` | string | no | Country the request is made from, as a two-letter code, e.g. US Default: `US`. |
| `target` | string | yes | Ticker symbol or Yahoo Finance quote URL, e.g. AAPL |

**Response fields:** `valuation_and_fundamentals`, `valuation_measures`, `financial_highlights`, `trading_information`, `analyst_price_targets`, `performance_overview`, `error`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/yahoo-finance/valuation" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"target": "AAPL"}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "valuation_and_fundamentals": {
    "market_capitalization": 0,
    "pe_ratio_ttm": 0.0,
    "pe_ratio_forward": 0.0,
    "eps_ttm": 0.0,
    "dividend_yield_pct": 0.0,
    "ex_dividend_date": "2026-01-01T12:00:00Z",
    "one_year_target_estimate": 0.0,
    "beta": 0.0
  },
  "valuation_measures": {
    "market_cap": {},
    "enterprise_value": {},
    "trailing_p_e": {},
    "forward_p_e": {},
    "peg_ratio_current": {},
    "price_sales": {},
    "price_book": {},
    "enterprise_value_revenue": {},
    "enterprise_value_ebitda": {}
  },
  "financial_highlights": {
    "fiscal_year": {},
    "profitability": {},
    "management_effectiveness": {},
    "income_statement": {},
    "balance_sheet": {},
    "cash_flow_statement": {}
  },
  "trading_information": {
    "stock_price_history": {},
    "share_statistics": {},
    "dividends_splits": {}
  },
  "analyst_price_targets": {
    "low": 0.0,
    "average": 0.0,
    "current": 0.0,
    "high": 0.0
  },
  "performance_overview": {},
  "error": "string",
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Yahoo Finance Valuation & Fundamentals",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

## More

- Python SDK and examples for all DataGuru APIs: [github.com/dataguru-cc/dataguru-python](https://github.com/dataguru-cc/dataguru-python) ([docs](https://dataguru-python.readthedocs.io/))
- Every API, with a live playground: [https://dataguru.cc/apis/](https://dataguru.cc/apis/)
- Use DataGuru from Claude, ChatGPT or Cursor through the MCP server: [https://dataguru.cc/mcp/](https://dataguru.cc/mcp/)
- Run thousands of inputs from a CSV at half price with batch jobs: [https://dataguru.cc/documentation/](https://dataguru.cc/documentation/)
- Other scraper APIs: [1688](https://github.com/dataguru-cc/1688-scraper-api), [Airbnb](https://github.com/dataguru-cc/airbnb-scraper-api), [Alibaba](https://github.com/dataguru-cc/alibaba-scraper-api), [AliExpress](https://github.com/dataguru-cc/aliexpress-scraper-api), [Amazon](https://github.com/dataguru-cc/amazon-scraper-api), [Apple App Store](https://github.com/dataguru-cc/apple-app-store-scraper-api), [arXiv](https://github.com/dataguru-cc/arxiv-scraper-api), [ASOS](https://github.com/dataguru-cc/asos-scraper-api), [Best Buy](https://github.com/dataguru-cc/best-buy-scraper-api), [Booking.com](https://github.com/dataguru-cc/booking-scraper-api), [Brave Search](https://github.com/dataguru-cc/brave-search-scraper-api), [CA State Bar](https://github.com/dataguru-cc/california-state-bar-scraper-api), [Capterra](https://github.com/dataguru-cc/capterra-scraper-api), [CoinGecko](https://github.com/dataguru-cc/coingecko-scraper-api), [CoinMarketCap](https://github.com/dataguru-cc/coinmarketcap-scraper-api), [Companies House](https://github.com/dataguru-cc/companies-house-scraper-api), [Costco](https://github.com/dataguru-cc/costco-scraper-api), [CourtListener](https://github.com/dataguru-cc/courtlistener-scraper-api), [Crunchbase](https://github.com/dataguru-cc/crunchbase-scraper-api), [Discord](https://github.com/dataguru-cc/discord-scraper-api), [DoorDash](https://github.com/dataguru-cc/doordash-scraper-api), [eBay](https://github.com/dataguru-cc/ebay-scraper-api), [Etsy](https://github.com/dataguru-cc/etsy-scraper-api), [Expedia](https://github.com/dataguru-cc/expedia-scraper-api), [Fiverr](https://github.com/dataguru-cc/fiverr-scraper-api), [FL Attorneys](https://github.com/dataguru-cc/florida-attorneys-scraper-api), [Flipkart](https://github.com/dataguru-cc/flipkart-scraper-api), [GitHub](https://github.com/dataguru-cc/github-scraper-api), [Glassdoor](https://github.com/dataguru-cc/glassdoor-scraper-api), [Google Flights](https://github.com/dataguru-cc/google-flights-scraper-api), [Google Patents](https://github.com/dataguru-cc/google-patents-scraper-api), [Google Play](https://github.com/dataguru-cc/google-play-scraper-api), [Google Scholar](https://github.com/dataguru-cc/google-scholar-scraper-api), [Google Search](https://github.com/dataguru-cc/google-search-scraper-api), [Grubhub](https://github.com/dataguru-cc/grubhub-scraper-api), [Home Depot](https://github.com/dataguru-cc/home-depot-scraper-api), [Hotels.com](https://github.com/dataguru-cc/hotels-com-scraper-api), [Instagram](https://github.com/dataguru-cc/instagram-scraper-api), [Investing.com](https://github.com/dataguru-cc/investing-com-scraper-api), [Justia](https://github.com/dataguru-cc/justia-scraper-api), [Kayak](https://github.com/dataguru-cc/kayak-scraper-api), [Kick](https://github.com/dataguru-cc/kick-scraper-api), [Lazada](https://github.com/dataguru-cc/lazada-scraper-api), [LinkedIn](https://github.com/dataguru-cc/linkedin-scraper-api), [MarketWatch](https://github.com/dataguru-cc/marketwatch-scraper-api), [Mercado Libre](https://github.com/dataguru-cc/mercado-libre-scraper-api), [Monster](https://github.com/dataguru-cc/monster-scraper-api), [NY Attorneys](https://github.com/dataguru-cc/new-york-attorneys-scraper-api), [OpenCorporates](https://github.com/dataguru-cc/opencorporates-scraper-api), [OpenTable](https://github.com/dataguru-cc/opentable-scraper-api), [PACER](https://github.com/dataguru-cc/pacer-scraper-api), [Pennsylvania Attorneys](https://github.com/dataguru-cc/pennsylvania-attorneys-scraper-api), [PitchBook](https://github.com/dataguru-cc/pitchbook-scraper-api), [Product Hunt](https://github.com/dataguru-cc/product-hunt-scraper-api), [PubMed](https://github.com/dataguru-cc/pubmed-scraper-api), [Reddit](https://github.com/dataguru-cc/reddit-scraper-api), [Redfin](https://github.com/dataguru-cc/redfin-scraper-api), [Resy](https://github.com/dataguru-cc/resy-scraper-api), [Rightmove](https://github.com/dataguru-cc/rightmove-scraper-api), [SEC EDGAR](https://github.com/dataguru-cc/sec-edgar-scraper-api), [Seeking Alpha](https://github.com/dataguru-cc/seeking-alpha-scraper-api), [Shopee](https://github.com/dataguru-cc/shopee-scraper-api), [Skyscanner](https://github.com/dataguru-cc/skyscanner-scraper-api), [Stack Overflow](https://github.com/dataguru-cc/stack-overflow-scraper-api), [Target](https://github.com/dataguru-cc/target-scraper-api), [TikTok](https://github.com/dataguru-cc/tiktok-scraper-api), [TradingView](https://github.com/dataguru-cc/tradingview-scraper-api), [TripAdvisor](https://github.com/dataguru-cc/tripadvisor-scraper-api), [Trulia](https://github.com/dataguru-cc/trulia-scraper-api), [TrustRadius](https://github.com/dataguru-cc/trustradius-scraper-api), [Twitch](https://github.com/dataguru-cc/twitch-scraper-api), [Uber Eats](https://github.com/dataguru-cc/uber-eats-scraper-api), [Upwork](https://github.com/dataguru-cc/upwork-scraper-api), [Vrbo](https://github.com/dataguru-cc/vrbo-scraper-api), [Walmart](https://github.com/dataguru-cc/walmart-scraper-api), [Wayfair](https://github.com/dataguru-cc/wayfair-scraper-api), [X (Twitter)](https://github.com/dataguru-cc/twitter-scraper-api), [YouTube](https://github.com/dataguru-cc/youtube-scraper-api), [Zillow](https://github.com/dataguru-cc/zillow-scraper-api), [ZoomInfo](https://github.com/dataguru-cc/zoominfo-scraper-api), [Zoopla](https://github.com/dataguru-cc/zoopla-scraper-api)

## License

The example code is MIT licensed. Use of the DataGuru API is subject to the [terms of service](https://dataguru.cc/terms/).
