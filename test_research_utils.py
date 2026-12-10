import pytest

from research_utils import (
    validate_symbol,
    extract_company_info,
    normalize_news,
)


# TEST 1: Valid stock symbol
def test_valid_symbol():
    assert validate_symbol(" reliance.ns ") == "RELIANCE.NS"


# TEST 2: Empty symbol
def test_empty_symbol():
    with pytest.raises(ValueError):
        validate_symbol("")


# TEST 3: Invalid symbol
def test_invalid_symbol():
    with pytest.raises(ValueError):
        validate_symbol("RELIANCE@123")


# TEST 4: Company information
def test_company_info():
    result = extract_company_info({
        "longName": "Reliance Industries",
        "sector": "Energy",
        "marketCap": 100000,
    })

    assert result["company_name"] == "Reliance Industries"
    assert result["sector"] == "Energy"
    assert result["market_cap"] == 100000


# TEST 5: Missing company information
def test_missing_company_info():
    result = extract_company_info({})

    assert result["sector"] == "Not available"
    assert result["market_cap"] is None


# TEST 6: News normalization
def test_normalize_news():
    result = normalize_news([
        {
            "title": "Company News",
            "summary": "Company announces results",
            "link": "https://example.com"
        }
    ])

    assert len(result) == 1
    assert result[0]["title"] == "Company News"
    assert result[0]["link"] == "https://example.com"


# TEST 7: Empty news
def test_empty_news():
    assert normalize_news([]) == []


# TEST 8: Malformed news
def test_malformed_news():
    result = normalize_news([None, "invalid", {}])

    assert len(result) == 1
    assert result[0]["title"] == "Title unavailable"


# TEST 9: Too many news items
def test_news_limit():
    news = [{"title": f"News {i}"} for i in range(6)]

    result = normalize_news(news)

    assert len(result) == 3
    # TEST 10: Non-string stock symbol
def test_non_string_symbol():
    with pytest.raises(ValueError):
        validate_symbol(None)


# TEST 11: Non-dictionary company information
def test_non_dict_company_info():
    result = extract_company_info(None)

    assert result["company_name"] == "Not available"
    assert result["sector"] == "Not available"


# TEST 12: Non-list news
def test_non_list_news():
    assert normalize_news(None) == []


# TEST 13: News with invalid content format
def test_news_with_invalid_content():
    result = normalize_news([
        {
            "content": "invalid content",
            "title": "Company News"
        }
    ])

    assert len(result) == 1
    assert result[0]["title"] == "Company News"