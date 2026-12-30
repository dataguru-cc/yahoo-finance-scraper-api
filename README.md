# Yahoo Finance Scraper API

Scrape Yahoo Finance with a JSON API. This repo has working Python examples for DataGuru's Yahoo Finance scraper APIs: Yahoo Finance Equity & ETF Quote, Yahoo Finance Financial Statements and Yahoo Finance Valuation & Fundamentals.

[DataGuru](https://dataguru.cc) runs the scraping, proxies, retries and parsing, and returns clean JSON. You pay only for successful requests, from $0.0006 per request, out of a prepaid balance: no subscription. New accounts get $1.00 of free credit.

## Yahoo Finance APIs

| API | What it returns | Price | Page |
| --- | --- | --- | --- |
| [Yahoo Finance Equity & ETF Quote](#yahoo-finance-equity-etf-quote) | Scrape equity and ETF quote data from Yahoo Finance including real-time price, change, bid/ask, ranges, volume, and exchange. | $0.0006 | [https://dataguru.cc/apis/yahoo-finance-equity-etf/](https://dataguru.cc/apis/yahoo-finance-equity-etf/) |
| [Yahoo Finance Financial Statements](#yahoo-finance-financial-statements) | Scrape income statement, balance sheet, and cash flow statement metrics from Yahoo Finance. | $0.0012 | [https://dataguru.cc/apis/yahoo-finance-financials/](https://dataguru.cc/apis/yahoo-finance-financials/) |
| [Yahoo Finance Valuation & Fundamentals](#yahoo-finance-valuation-fundamentals) | Scrape valuation and fundamental metrics from Yahoo Finance including market cap, trailing/forward P/E, EPS, dividend yield, ex-dividend date, target estimate, and beta. | $0.0009 | [https://dataguru.cc/apis/yahoo-finance-valuation/](https://dataguru.cc/apis/yahoo-finance-valuation/) |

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
- Price: $0.0006 per successful request ($0.60 per 1,000)
- Rate limit: 100 requests/minute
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
    "ticker_symbol": "AAPL",
    "company_name": "Apple Inc.",
    "exchange": "NASDAQ",
    "real_time_price": 333.11,
    "change_points": 0.44,
    "change_percentage": 0.13,
    "previous_close": 332.67,
    "open": 332.21,
    "bid_ask": {
      "bid": 330.02,
      "ask": 334.97,
      "bid_size": 400,
      "ask_size": 400
    },
    "days_range": {
      "low": 330.38,
      "high": 333.37
    },
    "fifty_two_week_range": {
      "low": 243.42,
      "high": 360.83
    },
    "volume": 2483175,
    "average_volume": 42717063,
    "currency": "USD"
  },
  "extended_hours": {},
  "additional_quote_statistics": {
    "market_cap_intraday": 4841000000000,
    "beta_5y_monthly": 1.07,
    "pe_ratio_ttm": 37.09,
    "eps_ttm": 8.98,
    "earnings_date_est": "Jan 28, 2027",
    "forward_dividend_yield": "1.08 (0.32%)",
    "1y_target_est": 350.33,
    "morningstar_rating": "Rating available with Stock Picks access"
  },
  "company_overview": {
    "description": "Apple Inc. designs, manufactures, and markets smartphones, personal computers, tablets, wearables, and accessories. The company offers iPhone, a line of smartphones; Mac, a line of personal computers; iPad, a line of multi-purpose tablets; and wearables, home, and accessories, including Apple Watch, AirPods, Beats products, Apple Vision Pro, Apple TV 4K, HomePod, and Apple HomeView, as well as…",
    "website": "https://www.apple.com",
    "full_time_employees": 167000,
    "fiscal_year_ends": "September 26",
    "sector": "Technology",
    "industry": "Consumer Electronics"
  },
  "performance_overview": {
    "ytd_return": {
      "AAPL": 22.95,
      "S&P 500 (^GSPC)": 2.38
    },
    "1_year_return": {
      "AAPL": 21.94,
      "S&P 500 (^GSPC)": 2.82
    },
    "3_year_return": {
      "AAPL": 70.78,
      "S&P 500 (^GSPC)": 48.51
    },
    "5_year_return": {
      "AAPL": 90.34,
      "S&P 500 (^GSPC)": 48.8
    }
  },
  "analyst_price_targets": {
    "low": 250.0,
    "average": 350.33,
    "current": 333.11,
    "high": 425.0
  },
  "people_also_watch": [
    {
      "ticker_symbol": "AMZN",
      "company_name": "Amazon.com, Inc.",
      "price": 256.67,
      "change_percentage": 1.34
    },
    {
      "ticker_symbol": "TSLA",
      "company_name": "Tesla, Inc.",
      "price": 376.58,
      "change_percentage": 3.86
    },
    {
      "ticker_symbol": "GOOG",
      "company_name": "Alphabet Inc.",
      "price": 264.85,
      "change_percentage": 0.69
    }
  ],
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
- Price: $0.0012 per successful request ($1.20 per 1,000)
- Rate limit: 100 requests/minute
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
    "period": "FY2023",
    "income_statement": {
      "revenue": 383285000000,
      "operating_income": 114301000000,
      "net_income": 96995000000
    },
    "balance_sheet": {
      "cash": 61560000000,
      "total_debt": 111090000000,
      "total_assets": 352580000000
    },
    "cash_flow_statement": {
      "operating_cash_flow": 110540000000,
      "capital_expenditures": 10960000000,
      "free_cash_flow": 106160000000
    }
  },
  "available_periods": [
    "TTM",
    "FY2026",
    "FY2025",
    "FY2024",
    "FY2023"
  ],
  "all_periods": {
    "income_statement": {
      "total_revenue": {
        "TTM": 478834000000,
        "FY2026": 478834000000,
        "FY2025": 416161000000,
        "FY2024": 391035000000,
        "FY2023": 383285000000
      },
      "cost_of_revenue": {
        "TTM": -245232000000,
        "FY2026": -245232000000,
        "FY2025": -220960000000,
        "FY2024": -210352000000,
        "FY2023": -214137000000
      },
      "gross_profit": {
        "TTM": 233602000000,
        "FY2026": 233602000000,
        "FY2025": 195201000000,
        "FY2024": 180683000000,
        "FY2023": 169148000000
      },
      "selling_general_and_administrative_expenses": {
        "TTM": -29774000000,
        "FY2026": -29774000000,
        "FY2025": -27601000000,
        "FY2024": -26097000000,
        "FY2023": -24932000000
      },
      "research_and_development_expenses": {
        "TTM": -45765000000,
        "FY2026": -45765000000,
        "FY2025": -34550000000,
        "FY2024": -31370000000,
        "FY2023": -29915000000
      },
      "operating_income_expenses": {
        "TTM": -75539000000,
        "FY2026": -75539000000,
        "FY2025": -62151000000,
        "FY2024": -57467000000,
        "FY2023": -54847000000
      },
      "total_operating_profit_loss": {
        "TTM": 158063000000,
        "FY2026": 158063000000,
        "FY2025": 133050000000,
        "FY2024": 123216000000,
        "FY2023": 114301000000
      },
      "total_net_finance_income_expense": {
        "TTM": null,
        "FY2026": null,
        "FY2025": null,
        "FY2024": null,
        "FY2023": -183000000
      },
      "other_income_expense_non_operating": {
        "TTM": 1174000000,
        "FY2026": 1174000000,
        "FY2025": -321000000,
        "FY2024": 269000000,
        "FY2023": -565000000
      },
      "non_operating_income_expenses_total": {
        "TTM": 1174000000,
        "FY2026": 1174000000,
        "FY2025": -321000000,
        "FY2024": 269000000,
        "FY2023": -565000000
      },
      "pretax_income": {
        "TTM": 159237000000,
        "FY2026": 159237000000,
        "FY2025": 132729000000,
        "FY2024": 123485000000,
        "FY2023": 113736000000
      },
      "provision_for_income_tax": {
        "TTM": -27062000000,
        "FY2026": -27062000000,
        "FY2025": -20719000000,
        "FY2024": -29749000000,
        "FY2023": -16741000000
      },
      "net_income_from_continuing_operations": {
        "TTM": 132175000000,
        "FY2026": 132175000000,
        "FY2025": 112010000000,
        "FY2024": 93736000000,
        "FY2023": 96995000000
      },
      "net_income_after_extraordinary_items_and_discontinued_operations": {
        "TTM": 132175000000,
        "FY2026": 132175000000,
        "FY2025": 112010000000,
        "FY2024": 93736000000,
        "FY2023": 96995000000
      },
      "net_income_after_non_controlling_minority_interests": {
        "TTM": 132175000000,
        "FY2026": 132175000000,
        "FY2025": 112010000000,
        "FY2024": 93736000000,
        "FY2023": 96995000000
      },
      "net_income_available_to_common_stockholders": {
        "TTM": 132175000000,
        "FY2026": 132175000000,
        "FY2025": 112010000000,
        "FY2024": 93736000000,
        "FY2023": 96995000000
      },
      "diluted_net_income_available_to_common_stockholders": {
        "TTM": 132175000000,
        "FY2026": 132175000000,
        "FY2025": 112010000000,
        "FY2024": 93736000000,
        "FY2023": 96995000000
      },
      "total_gross_dividends": {
        "TTM": 15704000000,
        "FY2026": 15704000000,
        "FY2025": 15413000000,
        "FY2024": 15218000000,
        "FY2023": null
      },
      "common_dividend_per_share": {
        "TTM": 1060.0,
        "FY2026": 1060.0,
        "FY2025": 1020.0,
        "FY2024": 980.0,
        "FY2023": 940.0
      },
      "basic_eps": {
        "TTM": 9010.0,
        "FY2026": 9010.0,
        "FY2025": 7490.0,
        "FY2024": 6110.0,
        "FY2023": 6160.0
      },
      "diluted_eps": {
        "TTM": 8980.0,
        "FY2026": 8980.0,
        "FY2025": 7460.0,
        "FY2024": 6080.0,
        "FY2023": 6130.0
      },
      "basic_weighted_average_shares_outstanding": {
        "TTM": 14661935000,
        "FY2026": 14661935000,
        "FY2025": 14948500000,
        "FY2024": 15343783000,
        "FY2023": 15744231000
      },
      "diluted_weighted_average_shares_outstanding": {
        "TTM": 14720306000,
        "FY2026": 14720306000,
        "FY2025": 15004697000,
        "FY2024": 15408095000,
        "FY2023": 15812547000
      },
      "reported_normalized_diluted_eps": {
        "TTM": null,
        "FY2026": null,
        "FY2025": null,
        "FY2024": 6750.0,
        "FY2023": null
      },
      "ebit": {
        "TTM": 159237000000,
        "FY2026": 159237000000,
        "FY2025": 132729000000,
        "FY2024": 123485000000,
        "FY2023": 113736000000
      },
      "ebitda": {
        "TTM": 172660000000,
        "FY2026": 172660000000,
        "FY2025": 144427000000,
        "FY2024": 134930000000,
        "FY2023": 125255000000
      },
      "normalized_ebitda": {
        "TTM": 186449000000,
        "FY2026": 186449000000,
        "FY2025": 157290000000,
        "FY2024": 146618000000,
        "FY2023": 136088000000
      },
      "normalized_income": {
        "TTM": 143619870000,
        "FY2026": 143619870000,
        "FY2025": 122866372000,
        "FY2024": 103982000000,
        "FY2023": 106235549000
      },
      "total_unusual_items": {
        "TTM": 13789000000,
        "FY2026": 13789000000,
        "FY2025": 12863000000,
        "FY2024": 11688000000,
        "FY2023": 10833000000
      }
    },
    "balance_sheet": {
      "total_assets": {
        "FY2023": 352580000000,
        "FY2024": 364980000000,
        "FY2025": 359240000000,
        "FY2026": 404550000000
      },
      "total_current_assets": {
        "FY2023": 143570000000,
        "FY2024": 152990000000,
        "FY2025": 147960000000,
        "FY2026": 173860000000
      },
      "cash_cash_equivalents_short_term_investments": {
        "FY2023": 61560000000,
        "FY2024": 65170000000,
        "FY2025": 54700000000,
        "FY2026": 56720000000
      },
      "inventories": {
        "FY2023": 6330000000,
        "FY2024": 7290000000,
        "FY2025": 5720000000,
        "FY2026": 14540000000
      },
      "trade_and_other_receivables_current": {
        "FY2023": 60990000000,
        "FY2024": 66240000000,
        "FY2025": 72960000000,
        "FY2026": 83710000000
      },
      "other_current_assets": {
        "FY2023": 14700000000,
        "FY2024": 14290000000,
        "FY2025": 14590000000,
        "FY2026": 18880000000
      },
      "total_non_current_assets": {
        "FY2023": 209020000000,
        "FY2024": 211990000000,
        "FY2025": 211280000000,
        "FY2026": 230690000000
      },
      "total_liabilities": {
        "FY2023": 290440000000,
        "FY2024": 308030000000,
        "FY2025": 285510000000,
        "FY2026": 292460000000
      },
      "total_equity": {
        "FY2023": 62150000000,
        "FY2024": 56950000000,
        "FY2025": 73730000000,
        "FY2026": 112090000000
      },
      "debt_maturity_schedule_total": {
        "FY2023": 111090000000,
        "FY2024": 106630000000,
        "FY2025": 98660000000,
        "FY2026": 80110000000
      },
      "capital_lease_obligation_maturity_schedule_total": {
        "FY2023": 1020000000,
        "FY2024": 896000000,
        "FY2025": 1230000000,
        "FY2026": 1460000000
      },
      "operating_lease_obligation_maturity_schedule_total": {
        "FY2023": 11820000000,
        "FY2024": 11530000000,
        "FY2025": 12490000000,
        "FY2026": 12910000000
      },
      "total_debt": {
        "FY2023": 111090000000,
        "FY2024": 106630000000,
        "FY2025": 98660000000,
        "FY2026": 80110000000
      },
      "net_debt": {
        "FY2023": 49530000000,
        "FY2024": 41460000000,
        "FY2025": 43960000000,
        "FY2026": 23390000000
      },
      "working_capital": {
        "FY2023": -1740000000,
        "FY2024": -23410000000,
        "FY2025": -17670000000,
        "FY2026": 3940000000
      },
      "invested_capital": {
        "FY2023": 173230000000,
        "FY2024": 163580000000,
        "FY2025": 172390000000,
        "FY2026": 192200000000
      },
      "tangible_book_value": {
        "FY2023": 62150000000,
        "FY2024": 56950000000,
        "FY2025": 62640000000,
        "FY2026": 91820000000
      },
      "common_equity_book_value": {
        "FY2023": 62150000000,
        "FY2024": 56950000000,
        "FY2025": 73730000000,
        "FY2026": 112090000000
      }
    },
    "cash_flow_statement": {
      "cash_flow_from_operating_activities_indirect": {
        "FY2023": 110540000000,
        "FY2024": 118250000000,
        "FY2025": 111480000000,
        "FY2026": 145100000000,
        "TTM": 145100000000
      },
      "cash_flow_from_investing_activities": {
        "FY2023": 3710000000,
        "FY2024": 2940000000,
        "FY2025": 15200000000,
        "FY2026": -17280000000,
        "TTM": -17280000000
      },
      "cash_flow_from_financing_activities": {
        "FY2023": -108490000000,
        "FY2024": -121980000000,
        "FY2025": -120690000000,
        "FY2026": -127450000000,
        "TTM": -127450000000
      },
      "cash_and_cash_equivalents_end_of_period": {
        "FY2023": 30740000000,
        "FY2024": 29940000000,
        "FY2025": 35930000000,
        "FY2026": 36310000000,
        "TTM": 36310000000
      },
      "free_cash_flow_to_firm": {
        "FY2023": 106160000000,
        "FY2024": 105160000000,
        "FY2025": 123770000000,
        "FY2026": 150910000000,
        "TTM": 150910000000
      },
      "capital_expenditure_calculated": {
        "FY2023": 10960000000,
        "FY2024": 9450000000,
        "FY2025": 12720000000,
        "FY2026": 9040000000,
        "TTM": 9040000000
      },
      "issuance_of_capital_stock": {
        "FY2023": 0,
        "FY2024": 0,
        "FY2025": 0,
        "FY2026": 0,
        "TTM": 0
      },
      "repurchase_of_capital_stock": {
        "FY2023": -77550000000,
        "FY2024": -94950000000,
        "FY2025": -90710000000,
        "FY2026": -86390000000,
        "TTM": -86390000000
      },
      "free_cash_flow_to_cash_flow_from_operating_activities": {
        "FY2023": 0.91,
        "FY2024": 0.92,
        "FY2025": 0.91,
        "FY2026": 0.94,
        "TTM": 0.94
      }
    }
  },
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
- Price: $0.0009 per successful request ($0.90 per 1,000)
- Rate limit: 100 requests/minute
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
    "market_capitalization": 4834000000000,
    "pe_ratio_ttm": 37.05,
    "pe_ratio_forward": 35.02,
    "eps_ttm": 8.98,
    "dividend_yield_pct": 0.32,
    "ex_dividend_date": "2026-11-12",
    "one_year_target_estimate": 350.33,
    "beta": 1.07
  },
  "valuation_measures": {
    "market_cap": {
      "Current": 4830000000000,
      "9/30/2026": 4860000000000,
      "6/30/2026": 4250000000000,
      "3/31/2026": 3730000000000,
      "12/31/2025": 4020000000000,
      "9/30/2025": 3780000000000
    },
    "enterprise_value": {
      "Current": 4860000000000,
      "9/30/2026": 4880000000000,
      "6/30/2026": 4270000000000,
      "3/31/2026": 3750000000000,
      "12/31/2025": 4060000000000,
      "9/30/2025": 3830000000000
    },
    "trailing_p_e": {
      "Current": 37.71,
      "9/30/2026": 38.19,
      "6/30/2026": 35.03,
      "3/31/2026": 32.13,
      "12/31/2025": 36.44,
      "9/30/2025": 38.64
    },
    "forward_p_e": {
      "Current": 35.02,
      "9/30/2026": 29.61,
      "6/30/2026": 30.39,
      "3/31/2026": 29.48,
      "12/31/2025": 32.79,
      "9/30/2025": 28.91
    },
    "peg_ratio_current": {
      "Current": 3.82,
      "9/30/2026": 3.4,
      "6/30/2026": 2.68,
      "3/31/2026": 1.97,
      "12/31/2025": 2.04,
      "9/30/2025": 2.6
    },
    "price_sales": {
      "Current": 10.41,
      "9/30/2026": 10.54,
      "6/30/2026": 9.51,
      "3/31/2026": 8.69,
      "12/31/2025": 9.8,
      "9/30/2025": 9.41
    },
    "price_book": {
      "Current": 43.9,
      "9/30/2026": 45.25,
      "6/30/2026": 39.86,
      "3/31/2026": 42.31,
      "12/31/2025": 54.47,
      "9/30/2025": 57.47
    },
    "enterprise_value_revenue": {
      "Current": 10.15,
      "9/30/2026": 10.46,
      "6/30/2026": 9.45,
      "3/31/2026": 8.61,
      "12/31/2025": 9.76,
      "9/30/2025": 9.36
    },
    "enterprise_value_ebitda": {
      "Current": 28.14,
      "9/30/2026": 28.89,
      "6/30/2026": 26.62,
      "3/31/2026": 24.51,
      "12/31/2025": 28.12,
      "9/30/2025": 27.13
    }
  },
  "financial_highlights": {
    "fiscal_year": {
      "fiscal_year_ends": "2026-09-26",
      "most_recent_quarter_mrq": "2026-09-26"
    },
    "profitability": {
      "profit_margin": 27.6,
      "operating_margin_ttm": 33.01
    },
    "management_effectiveness": {
      "return_on_assets_ttm": 25.87,
      "return_on_equity_ttm": 142.26
    },
    "income_statement": {
      "revenue_ttm": 478830000000,
      "revenue_per_share_ttm": 32.66,
      "quarterly_revenue_growth_yoy": 11.7,
      "gross_profit_ttm": 233600000000,
      "ebitda": 171490000000,
      "net_income_avi_to_common_ttm": 132180000000,
      "diluted_eps_ttm": 8.98,
      "quarterly_earnings_growth_yoy": 11.8
    },
    "balance_sheet": {
      "total_cash_mrq": 56720000000,
      "total_cash_per_share_mrq": 3.9,
      "total_debt_mrq": 94480000000,
      "total_debt_equity_mrq": 84.29,
      "current_ratio_mrq": 1.02,
      "book_value_per_share_mrq": 7.71
    },
    "cash_flow_statement": {
      "operating_cash_flow_ttm": 145100000000,
      "levered_free_cash_flow_ttm": 105660000000
    }
  },
  "trading_information": {
    "stock_price_history": {
      "beta_5y_monthly": 1.07,
      "52_week_change": 21.14,
      "s_p_500_52_week_change": 2.71,
      "52_week_high": 360.83,
      "52_week_low": 243.42,
      "50_day_moving_average": 345.95,
      "200_day_moving_average": 309.3
    },
    "share_statistics": {
      "avg_vol_3_month": 42720000,
      "avg_vol_10_day": 36540000,
      "shares_outstanding": 14530000000,
      "implied_shares_outstanding": 14530000000,
      "float": 14510000000,
      "held_by_insiders": 1.69,
      "held_by_institutions": 66.55,
      "shares_short_11_30_2026": 164840000,
      "short_ratio_11_30_2026": 3.23,
      "short_of_float_11_30_2026": 1.14,
      "short_of_shares_outstanding_11_30_2026": 1.13,
      "shares_short_prior_month_10_30_2026": 144790000
    },
    "dividends_splits": {
      "forward_annual_dividend_rate": 1.08,
      "forward_annual_dividend_yield": 0.32,
      "trailing_annual_dividend_rate": 1.06,
      "trailing_annual_dividend_yield": 0.31,
      "5_year_average_dividend_yield": 0.46,
      "payout_ratio": 11.8,
      "dividend_date": "2026-11-16",
      "ex_dividend_date": "2026-11-12",
      "last_split_factor": "4:1",
      "last_split_date": "2020-08-31"
    }
  },
  "analyst_price_targets": {
    "low": 250.0,
    "average": 350.33,
    "current": 332.67,
    "high": 425.0
  },
  "performance_overview": {
    "ytd_return": {
      "AAPL": 22.79,
      "S&P 500 (^GSPC)": 2.03
    },
    "1_year_return": {
      "AAPL": 19.96,
      "S&P 500 (^GSPC)": 2.3
    },
    "3_year_return": {
      "AAPL": 70.1,
      "S&P 500 (^GSPC)": 47.99
    },
    "5_year_return": {
      "AAPL": 95.51,
      "S&P 500 (^GSPC)": 50.72
    }
  },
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
- Other scraper APIs: [1688](https://github.com/dataguru-cc/1688-scraper-api), [Airbnb](https://github.com/dataguru-cc/airbnb-scraper-api), [Alibaba](https://github.com/dataguru-cc/alibaba-scraper-api), [AliExpress](https://github.com/dataguru-cc/aliexpress-scraper-api), [Amazon](https://github.com/dataguru-cc/amazon-scraper-api), [Apple App Store](https://github.com/dataguru-cc/apple-app-store-scraper-api), [arXiv](https://github.com/dataguru-cc/arxiv-scraper-api), [ASOS](https://github.com/dataguru-cc/asos-scraper-api), [Best Buy](https://github.com/dataguru-cc/best-buy-scraper-api), [Booking.com](https://github.com/dataguru-cc/booking-scraper-api), [Brave Search](https://github.com/dataguru-cc/brave-search-scraper-api), [CA State Bar](https://github.com/dataguru-cc/california-state-bar-scraper-api), [Capterra](https://github.com/dataguru-cc/capterra-scraper-api), [CoinGecko](https://github.com/dataguru-cc/coingecko-scraper-api), [CoinMarketCap](https://github.com/dataguru-cc/coinmarketcap-scraper-api), [Companies House](https://github.com/dataguru-cc/companies-house-scraper-api), [Costco](https://github.com/dataguru-cc/costco-scraper-api), [CourtListener](https://github.com/dataguru-cc/courtlistener-scraper-api), [Crunchbase](https://github.com/dataguru-cc/crunchbase-scraper-api), [Direct Macro](https://github.com/dataguru-cc/direct-macro-scraper-api), [Discord](https://github.com/dataguru-cc/discord-scraper-api), [DoorDash](https://github.com/dataguru-cc/doordash-scraper-api), [eBay](https://github.com/dataguru-cc/ebay-scraper-api), [Etsy](https://github.com/dataguru-cc/etsy-scraper-api), [Expedia](https://github.com/dataguru-cc/expedia-scraper-api), [Fiverr](https://github.com/dataguru-cc/fiverr-scraper-api), [FL Attorneys](https://github.com/dataguru-cc/florida-attorneys-scraper-api), [Flipkart](https://github.com/dataguru-cc/flipkart-scraper-api), [GitHub](https://github.com/dataguru-cc/github-scraper-api), [Glassdoor](https://github.com/dataguru-cc/glassdoor-scraper-api), [Google Flights](https://github.com/dataguru-cc/google-flights-scraper-api), [Google Patents](https://github.com/dataguru-cc/google-patents-scraper-api), [Google Play](https://github.com/dataguru-cc/google-play-scraper-api), [Google Scholar](https://github.com/dataguru-cc/google-scholar-scraper-api), [Google Search](https://github.com/dataguru-cc/google-search-scraper-api), [Grubhub](https://github.com/dataguru-cc/grubhub-scraper-api), [Home Depot](https://github.com/dataguru-cc/home-depot-scraper-api), [Hotels.com](https://github.com/dataguru-cc/hotels-com-scraper-api), [Instagram](https://github.com/dataguru-cc/instagram-scraper-api), [Investing.com](https://github.com/dataguru-cc/investing-com-scraper-api), [Justia](https://github.com/dataguru-cc/justia-scraper-api), [Kayak](https://github.com/dataguru-cc/kayak-scraper-api), [Kick](https://github.com/dataguru-cc/kick-scraper-api), [Lazada](https://github.com/dataguru-cc/lazada-scraper-api), [LinkedIn](https://github.com/dataguru-cc/linkedin-scraper-api), [MarketWatch](https://github.com/dataguru-cc/marketwatch-scraper-api), [Mercado Libre](https://github.com/dataguru-cc/mercado-libre-scraper-api), [Monster](https://github.com/dataguru-cc/monster-scraper-api), [NY Attorneys](https://github.com/dataguru-cc/new-york-attorneys-scraper-api), [OpenCorporates](https://github.com/dataguru-cc/opencorporates-scraper-api), [OpenTable](https://github.com/dataguru-cc/opentable-scraper-api), [PACER](https://github.com/dataguru-cc/pacer-scraper-api), [Pennsylvania Attorneys](https://github.com/dataguru-cc/pennsylvania-attorneys-scraper-api), [PitchBook](https://github.com/dataguru-cc/pitchbook-scraper-api), [Product Hunt](https://github.com/dataguru-cc/product-hunt-scraper-api), [PubMed](https://github.com/dataguru-cc/pubmed-scraper-api), [Reddit](https://github.com/dataguru-cc/reddit-scraper-api), [Redfin](https://github.com/dataguru-cc/redfin-scraper-api), [Resy](https://github.com/dataguru-cc/resy-scraper-api), [Rightmove](https://github.com/dataguru-cc/rightmove-scraper-api), [SEC EDGAR](https://github.com/dataguru-cc/sec-edgar-scraper-api), [Seeking Alpha](https://github.com/dataguru-cc/seeking-alpha-scraper-api), [SHEIN](https://github.com/dataguru-cc/shein-scraper-api), [Shopee](https://github.com/dataguru-cc/shopee-scraper-api), [Skyscanner](https://github.com/dataguru-cc/skyscanner-scraper-api), [Stack Overflow](https://github.com/dataguru-cc/stack-overflow-scraper-api), [State Bar of Texas](https://github.com/dataguru-cc/state-bar-of-texas-scraper-api), [Taobao](https://github.com/dataguru-cc/taobao-scraper-api), [Target](https://github.com/dataguru-cc/target-scraper-api), [TikTok](https://github.com/dataguru-cc/tiktok-scraper-api), [TradingView](https://github.com/dataguru-cc/tradingview-scraper-api), [TripAdvisor](https://github.com/dataguru-cc/tripadvisor-scraper-api), [Trulia](https://github.com/dataguru-cc/trulia-scraper-api), [TrustRadius](https://github.com/dataguru-cc/trustradius-scraper-api), [Twitch](https://github.com/dataguru-cc/twitch-scraper-api), [Uber Eats](https://github.com/dataguru-cc/uber-eats-scraper-api), [Upwork](https://github.com/dataguru-cc/upwork-scraper-api), [USPTO](https://github.com/dataguru-cc/uspto-scraper-api), [Vrbo](https://github.com/dataguru-cc/vrbo-scraper-api), [Walmart](https://github.com/dataguru-cc/walmart-scraper-api), [Wayfair](https://github.com/dataguru-cc/wayfair-scraper-api), [WIPO](https://github.com/dataguru-cc/wipo-scraper-api), [X (Twitter)](https://github.com/dataguru-cc/twitter-scraper-api), [Yelp](https://github.com/dataguru-cc/yelp-scraper-api), [YouTube](https://github.com/dataguru-cc/youtube-scraper-api), [Zillow](https://github.com/dataguru-cc/zillow-scraper-api), [ZoomInfo](https://github.com/dataguru-cc/zoominfo-scraper-api), [Zoopla](https://github.com/dataguru-cc/zoopla-scraper-api)

## License

The example code is MIT licensed. Use of the DataGuru API is subject to the [terms of service](https://dataguru.cc/terms/).
