from dotenv import load_dotenv
from google import genai
import streamlit as st
import yfinance as yf
import os

# ---------------- CONFIGURATION ----------------

load_dotenv()

st.set_page_config(
    page_title="ArthaLens",
    page_icon="arthalens_logo.jpeg",
    layout="wide"
)

api_key = os.getenv("GEMINI_API_KEY")

if api_key:
    client = genai.Client(api_key=api_key)
else:
    client = None

# Store research data between Streamlit reruns
if "research_data" not in st.session_state:
    st.session_state.research_data = None

# ---------------- APP HEADER ----------------

st.image("arthalens_logo.jpeg", width=450)

st.subheader("AI-Powered Autonomous Research Desk")
st.write("Indian Stock Market Research")
st.divider()

# ---------------- STOCK INPUT ----------------

symbol = st.text_input(
    "Enter NSE Stock Symbol",
    value="RELIANCE.NS",
    help="Examples: RELIANCE.NS, TCS.NS, INFY.NS"
)

# ---------------- START RESEARCH ----------------

if st.button("🔍 Start Research", type="primary"):

    symbol = symbol.strip().upper()

    if not symbol:
        st.error("Please enter a stock symbol.")

    else:
        try:
            with st.spinner("Collecting stock data and company news..."):

                stock = yf.Ticker(symbol)

                # Historical stock data
                history = stock.history(
                    period="1mo",
                    interval="1d"
                )

                if history.empty:
                    st.error("No stock data found. Please check the symbol.")
                    st.session_state.research_data = None

                else:
                    latest_price = float(history["Close"].iloc[-1])

                    if len(history) >= 2:
                        previous_price = float(history["Close"].iloc[-2])
                    else:
                        previous_price = latest_price

                    change = latest_price - previous_price

                    percentage = (
                        (change / previous_price) * 100
                        if previous_price != 0 else 0
                    )

                    # Company information
                    try:
                        info = stock.info or {}
                    except Exception:
                        info = {}

                    company_name = info.get("longName", symbol)
                    sector = info.get("sector", "Not available")
                    industry = info.get("industry", "Not available")
                    website = info.get("website", "Not available")

                    market_cap = info.get("marketCap")
                    pe_ratio = info.get("trailingPE")
                    dividend = info.get("dividendYield")

                    # Collect news
                    news_items = []

                    try:
                        raw_news = stock.news or []

                        for item in raw_news[:5]:
                            content = item.get("content") or {}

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
                                "title": title,
                                "summary": summary,
                                "link": link
                            })

                    except Exception:
                        news_items = []

                    # Save all fetched information
                    st.session_state.research_data = {
                        "symbol": symbol,
                        "company_name": company_name,
                        "sector": sector,
                        "industry": industry,
                        "website": website,
                        "latest_price": latest_price,
                        "previous_price": previous_price,
                        "change": change,
                        "percentage": percentage,
                        "latest_date": str(history.index[-1].date()),
                        "market_cap": market_cap,
                        "pe_ratio": pe_ratio,
                        "dividend": dividend,
                        "history": history["Close"].tolist(),
                        "history_dates": [
                            str(date.date()) for date in history.index
                        ],
                        "news": news_items
                    }

                    st.success("Stock research data retrieved successfully!")

        except Exception as e:
            st.error(f"Unable to complete research: {e}")
            st.session_state.research_data = None

# ---------------- DISPLAY STOCK RESEARCH ----------------

research = st.session_state.research_data

if research:

    st.divider()
    st.header("📈 Stock Overview")

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Latest Available Price",
        f"₹{research['latest_price']:.2f}"
    )

    col2.metric(
        "Previous Close",
        f"₹{research['previous_price']:.2f}"
    )

    col3.metric(
        "Daily Change",
        f"{research['percentage']:.2f}%",
        f"₹{research['change']:.2f}"
    )

    st.caption(
        f"Latest available data date: {research['latest_date']}"
    )

    # ---------------- STOCK CHART ----------------

    st.subheader("📊 Historical Stock Price")

    st.line_chart(research["history"])

    # ---------------- COMPANY PROFILE ----------------

    st.divider()
    st.header("🏢 Company Profile")

    st.write("**Company Name:**", research["company_name"])
    st.write("**Stock Symbol:**", research["symbol"])
    st.write("**Sector:**", research["sector"])
    st.write("**Industry:**", research["industry"])
    st.write("**Website:**", research["website"])

    # ---------------- FINANCIAL METRICS ----------------

    st.subheader("💰 Financial Metrics")

    market_cap = research["market_cap"]
    pe_ratio = research["pe_ratio"]
    dividend = research["dividend"]

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Market Capitalisation",
        f"₹{market_cap:,.0f}"
        if market_cap is not None else "N/A"
    )

    col2.metric(
        "P/E Ratio",
        f"{pe_ratio:.2f}"
        if pe_ratio is not None else "N/A"
    )

    col3.metric(
        "Dividend Yield",
        f"{dividend * 100:.2f}%"
        if dividend is not None else "N/A"
    )

    # ---------------- COMPANY NEWS ----------------

    st.divider()
    st.header("📰 Latest Company News")

    if research["news"]:

        for index, item in enumerate(research["news"], start=1):

            st.subheader(item["title"])
            st.write(item["summary"])

            if item["link"]:
                st.markdown(
                    f"[Read Full Article]({item['link']})"
                )

            st.divider()

    else:
        st.info("No company news is currently available.")

    # ---------------- AI RESEARCH ANALYSIS ----------------

    st.divider()
    st.header("🤖 ArthaLens AI Research Desk")

    if st.button("Analyze with ArthaLens AI", type="primary"):

        if not client:
            st.error(
                "Gemini API key not found. Please check your .env file."
            )

        else:
            with st.spinner(
                "ArthaLens AI is analyzing stock data and news..."
            ):

                news_text = ""

                for index, item in enumerate(research["news"], start=1):
                    news_text += (
                        f"\nNews {index}:\n"
                        f"Title: {item['title']}\n"
                        f"Summary: {item['summary']}\n"
                        f"Source URL: {item['link'] or 'Not available'}\n"
                    )

                prompt = f"""
You are ArthaLens, an evidence-based AI financial research assistant.

Analyze the following information about an Indian listed company.

COMPANY INFORMATION:
Company: {research['company_name']}
Stock Symbol: {research['symbol']}
Sector: {research['sector']}
Industry: {research['industry']}

STOCK DATA:
Latest Available Price: ₹{research['latest_price']:.2f}
Previous Close: ₹{research['previous_price']:.2f}
Price Change: ₹{research['change']:.2f}
Percentage Change: {research['percentage']:.2f}%
Data Date: {research['latest_date']}

FINANCIAL METRICS:
Market Capitalisation: {market_cap if market_cap is not None else 'Not available'}
P/E Ratio: {pe_ratio if pe_ratio is not None else 'Not available'}
Dividend Yield: {dividend if dividend is not None else 'Not available'}

RECENT COMPANY NEWS:
{news_text if news_text else 'No company news was retrieved.'}

INSTRUCTIONS:

1. Company Research Summary:
Explain the company and the available stock information.

2. Bullish Case:
Explain possible positive factors supported by the supplied data.

3. Bearish Case:
Explain possible negative factors supported by the supplied data.

4. News and Sentiment:
Analyze the supplied news. Do not invent news or claim that a headline
proves something that its summary does not establish.

5. Key Risks:
Identify important risks and missing information.

6. Probabilistic Outlook:
Give a cautious short-term outlook with probabilities for:
- Positive scenario
- Neutral scenario
- Negative scenario

The three probabilities must total 100%.
Clearly state that these are AI-generated estimates, not calibrated
predictions. If the supplied evidence is insufficient, say so.

7. Final Balanced Conclusion:
Give a simple, balanced explanation.

EVIDENCE RULES:
- Use only the information supplied above for company-specific facts.
- Do not invent financial figures, events, or sources.
- Attach source references to factual claims:
  [S1] Yahoo Finance historical stock data.
  [S2] Yahoo Finance company profile and financial metrics.
  [N1], [N2], etc. refer to the supplied news items and their URLs.
- If evidence is missing, clearly say "Information not available".
- Separate facts from estimates and opinions.

IMPORTANT:
This is educational research, not financial advice.
Do not tell users to buy or sell.
Never promise returns.
"""

                try:
                    response = client.models.generate_content(
                        model="gemini-3.5-flash-lite",
                        contents=prompt
                    )

                    st.subheader("📑 ArthaLens Research Report")

                    if response.text:
                        st.markdown(response.text)
                    else:
                        st.warning("The AI returned an empty response.")

                except Exception as e:
                    st.error(f"AI Research Error: {e}")

    st.info(
        "Data source: Yahoo Finance. Data may be delayed or incomplete "
        "and is not guaranteed to represent real-time NSE prices. "
        "AI-generated analysis may contain errors. "
        "For educational research only, not financial advice."
    )

# ---------------- FOOTER ----------------

st.divider()

st.caption(
    "ArthaLens | AI Research Desk | Under Development"
)