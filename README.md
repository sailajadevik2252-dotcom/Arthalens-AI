# Arthalens-AI
# ArthaLens – AI-Powered Autonomous Research Desk

## Project Overview
ArthaLens is an AI-powered financial research desk designed to help users understand Indian stock market information through data analysis and AI-generated research reports.

It combines stock market data from Yahoo Finance with Google's Gemini AI to provide simple, structured company research.

## Problem Statement
Investors and researchers often need to collect information from multiple sources to understand a company's stock performance, financial metrics, and recent news.

ArthaLens aims to simplify this research process through a single dashboard.

## Features Implemented
- Indian stock symbol search (NSE).
- Historical stock price visualization.
- Company profile and sector information.
- Financial metrics such as market capitalization, P/E ratio, and dividend yield.
- Latest available company news.
- Gemini AI-generated research reports.
- Bullish and bearish analysis.
- Risk identification and probabilistic outlook.

## Technologies Used
- Python
- Streamlit
- Yahoo Finance (yfinance)
- Google Gemini AI
- Pandas
- Plotly

## Data Sources
- Yahoo Finance for stock prices, company information, financial metrics, and available news.
- Google Gemini API for AI-generated research analysis.

## Installation and Setup

1. Clone this repository:

   git clone https://github.com/sailajadevik2252-dotcom/Arthalens-AI.git

2. Open the project folder.

3. Install dependencies:

   pip install -r requirements.txt

4. Create a `.env` file in the project folder and add your Gemini API key:

   GEMINI_API_KEY=xxxxxxxxxxxxx

5. Run the application:

   streamlit run app.py

## AI Usage Disclosure
Google Gemini AI is used to generate company research summaries, bullish and bearish analysis, risk identification, and probabilistic scenarios.

AI-generated outputs may contain errors and should be independently verified.

## Disclaimer
ArthaLens is an educational research prototype. It does not provide financial advice, buy/sell recommendations, or guaranteed returns. It does not execute real trades.

## Project Status
Prototype under development.

## Developer
Created as a hackathon project.
