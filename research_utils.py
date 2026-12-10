import re


def validate_symbol(symbol: str) -> str:
    """Validate and normalize an Indian stock symbol."""

    if not isinstance(symbol, str):
        raise ValueError("Stock symbol must be text.")

    symbol = symbol.strip().upper()

    if not symbol:
        raise ValueError("Please enter a stock symbol.")

    if len(symbol) > 20 or not re.fullmatch(
        r"[A-Z0-9][A-Z0-9.-]*", symbol
    ):
        raise ValueError("Invalid stock symbol format.")

    return symbol


def extract_company_info(info: dict) -> dict:
    """Extract useful company details safely."""

    if not isinstance(info, dict):
        info = {}

    return {
        "company_name": info.get("longName", "Not available"),
        "sector": info.get("sector", "Not available"),
        "industry": info.get("industry", "Not available"),
        "website": info.get("website", "Not available"),
        "market_cap": info.get("marketCap"),
        "pe_ratio": info.get("trailingPE"),
        "dividend": info.get("dividendYield"),
    }


def normalize_news(raw_news: list) -> list:
    """Convert Yahoo Finance news into a consistent format."""

    if not isinstance(raw_news, list):
        return []

    news_items = []

    for item in raw_news[:5]:

        if not isinstance(item, dict):
            continue

        content = item.get("content") or {}

        if not isinstance(content, dict):
            content = {}

        title = (
            content.get("title")
            or item.get("title")
            or "Title unavailable"
        )

        summary = (
            content.get("summary")
            or item.get("summary")
            or "No summary available."
        )

        url_data = (
            content.get("canonicalUrl")
            or content.get("clickThroughUrl")
            or {}
        )

        link = (
            url_data.get("url")
            if isinstance(url_data, dict)
            else None
        )

        if not link:
            link = item.get("link")

        news_items.append({
            "title": str(title)[:300],
            "summary": str(summary)[:1000],
            "link": str(link) if link else None,
        })

    return news_items

def validate_citations(report, valid_source_ids):
    """Check whether report citations use valid source IDs."""

    valid_ids = set(valid_source_ids)

    used_ids = set(
        re.findall(r"\[([A-Z]\d+)\]", report)
    )

    invalid_ids = sorted(used_ids - valid_ids)
    missing_ids = sorted(valid_ids - used_ids)

    uncited_claims = []

    for line in report.splitlines():
        line = line.strip()

        if not line or line.startswith("#"):
            continue

        if re.search(r"\[([A-Z]\d+)\]", line):
            continue

        if len(line.split()) >= 5:
            uncited_claims.append(line)

    return {
        "valid_citations": sorted(used_ids & valid_ids),
        "invalid_citations": invalid_ids,
        "unused_sources": missing_ids,
        "uncited_claims": uncited_claims,
        "passed": len(invalid_ids) == 0
        and len(uncited_claims) == 0
    }
