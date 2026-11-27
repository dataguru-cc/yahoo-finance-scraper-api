"""Yahoo Finance scraper API: DataGuru Python SDK example.

Runs DataGuru's Yahoo Finance APIs and prints the JSON they return:
  - Yahoo Finance Equity & ETF Quote: $0.0022 per successful request ($2.20 per 1,000)
  - Yahoo Finance Financial Statements: $0.0022 per successful request ($2.20 per 1,000)
  - Yahoo Finance Valuation & Fundamentals: $0.0022 per successful request ($2.20 per 1,000)

Setup:
    pip install -r requirements.txt
    export DATAGURU_API_KEY="your key"   # free credit at https://dashboard.dataguru.cc

Run:
    python examples/sdk_example.py            # every API below
    python examples/sdk_example.py yahoo-finance-equity-etf
"""
import json
import sys
from pathlib import Path

from dataguru import DataGuru, DataGuruError

def yahoo_finance_equity_etf(dg):
    """Yahoo Finance Equity & ETF Quote: Scrape equity and ETF quote data from Yahoo Finance including real-time price, change, bid/ask, ranges, volume, and exchange."""
    return dg.call(
        "yahoo-finance-equity-etf",
        target="AAPL",
    )


def yahoo_finance_financials(dg):
    """Yahoo Finance Financial Statements: Scrape income statement, balance sheet, and cash flow statement metrics from Yahoo Finance."""
    return dg.call(
        "yahoo-finance-financials",
        target="AAPL",
    )


def yahoo_finance_valuation(dg):
    """Yahoo Finance Valuation & Fundamentals: Scrape valuation and fundamental metrics from Yahoo Finance including market cap, trailing/forward P/E, EPS, dividend yield, ex-dividend date, target estimate, and beta."""
    return dg.call(
        "yahoo-finance-valuation",
        target="AAPL",
    )


EXAMPLES = {
    "yahoo-finance-equity-etf": yahoo_finance_equity_etf,
    "yahoo-finance-financials": yahoo_finance_financials,
    "yahoo-finance-valuation": yahoo_finance_valuation,
}
DEFAULT = ['yahoo-finance-equity-etf', 'yahoo-finance-financials', 'yahoo-finance-valuation']


def main(names):
    out = Path("output")
    out.mkdir(exist_ok=True)
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        for name in names:
            data = EXAMPLES[name](dg)
            (out / f"{name}.json").write_text(json.dumps(data, indent=2, ensure_ascii=False))
            print(f"{name}: saved output/{name}.json")
            print(json.dumps(data, indent=2, ensure_ascii=False)[:1500])


if __name__ == "__main__":
    names = sys.argv[1:] or DEFAULT
    unknown = [n for n in names if n not in EXAMPLES]
    if unknown:
        sys.exit(f"Unknown API {unknown}. Choose from: {', '.join(EXAMPLES)}")
    try:
        main(names)
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
