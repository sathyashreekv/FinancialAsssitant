# Global Financial Data Agent 🌍

## 🔗 Live Demo
**[Click here to view the live app](https://financialasssitant-4zlhgonb3af8yfytr8n92m.streamlit.app/)**

## 📸 Screenshots

### Dashboard Overview
![Dashboard](screenshots/dashboard.png)

### Currency Exchange Rates
![Currency](screenshots/currency.png)

### Stock Market Indices with Map
![Stock Market](screenshots/stock-map.png)

### AI Analysis
![AI Analysis](screenshots/ai-analysis.png)

---

## Overview
An LLM-powered financial agent built with **LangChain** and **Gemini AI** that provides real-time currency exchange rates, stock market data, and interactive visualizations for major countries.

## What It Does

This application demonstrates an **AI Agent** that:

1. **Understands Natural Language**: You ask about a country (e.g., "Japan"), and the agent automatically:
   - Identifies the official currency
   - Fetches real-time exchange rates
   - Retrieves current stock market indices
   - Displays stock exchange location on a map

2. **Uses Tools Autonomously**: The LangChain agent decides which tools to call:
   - `get_exchange_rate`: Fetches currency conversion rates
   - `get_stock_data`: Gets live stock index values from Yahoo Finance

3. **Provides Interactive Dashboard**:
   - 💱 Currency exchange rates (to USD, INR, GBP, EUR)
   - 📈 Stock market indices with real-time values and % change
   - 📍 Google Maps pin showing stock exchange headquarters
   - 📊 5-day trend chart for indices
   - 🤖 AI-generated financial summary

## Key Concepts Explained

### What is an LLM Agent?
An **LLM Agent** is an AI system that:
- Takes a goal/question from the user
- Decides which tools to use
- Calls those tools autonomously
- Synthesizes the results into a coherent answer

**Example Flow**:
```
User: "Give me currency and stock market details for Japan"
↓
Agent thinks: "I need currency code, exchange rates, and stock data"
↓
Agent calls: get_exchange_rate("JPY")
Agent calls: get_stock_data("^N225")
↓
Agent synthesizes: "Japan uses JPY. 1 JPY = 0.0067 USD. Nikkei 225 is at 38,500..."
```

### LangChain Framework
**LangChain** provides:
- Tool binding to LLMs
- Agent execution loops
- Message handling between LLM and tools
- Structured output parsing

### Tools Used
1. **Yahoo Finance API** (`yfinance`): Real-time stock data
2. **ExchangeRate-API**: Live currency conversion rates
3. **Gemini AI**: Google's LLM for reasoning and tool selection
4. **Streamlit**: Interactive web dashboard
5. **Plotly**: Interactive charts

## Features Implemented

✅ Official currency identification  
✅ Real-time exchange rates (1 unit → USD, INR, GBP, EUR)  
✅ Major stock exchange names and indices  
✅ Current index values with % change  
✅ Google Maps pin for stock exchange HQ  
✅ Interactive dashboard with charts  
✅ AI-powered analysis  

## Supported Countries
- 🇯🇵 Japan (JPY, Nikkei 225)
- 🇮🇳 India (INR, Nifty 50, Sensex)
- 🇺🇸 USA (USD, S&P 500, Dow Jones)
- 🇬🇧 UK (GBP, FTSE 100)
- 🇨🇳 China (CNY, Shanghai Composite)
- 🇰🇷 South Korea (KRW, KOSPI)

## Setup Instructions

1. **Install Dependencies**:
```bash
pip install streamlit yfinance requests langchain-google-genai langchain-core python-dotenv pandas plotly
```

2. **Set API Keys** in `.env`:
```
GOOGLE_API_KEY=your_gemini_api_key
EXCHANGE_RATE_API_KEY=your_exchange_rate_api_key
```

3. **Run the App**:
```bash
streamlit run agent.py
```

## Sample Prompts
- "Give me currency and stock market details for Japan"
- "Show me India's financial data"
- "What's the current market status in USA?"
- "Analyze South Korea's stock market"

## Architecture

```
User Input → LangChain Agent → Gemini LLM
                ↓
        Tool Selection & Execution
                ↓
    [get_exchange_rate] [get_stock_data]
                ↓
        Data Aggregation
                ↓
    Streamlit Dashboard Display
    (Metrics, Map, Charts, AI Summary)
```

## Dashboard Components

1. **Currency Metrics**: Shows exchange rates in a 5-column layout
2. **Stock Indices**: Real-time values with color-coded % change
3. **Map View**: Interactive map showing stock exchange location
4. **Trend Chart**: 5-day historical data visualization
5. **AI Summary**: Natural language analysis of the financial data

## Why This Matters

This project demonstrates:
- **Autonomous AI**: Agent decides which tools to use
- **Real-time Data**: Live financial information
- **Multi-modal Output**: Text, numbers, maps, and charts
- **Production-ready**: Error handling, API quota management
- **Extensible**: Easy to add more countries/tools

## Technologies
- **Framework**: LangChain
- **LLM**: Google Gemini (gemini-flash-latest)
- **Tools**: Yahoo Finance, ExchangeRate-API
- **UI**: Streamlit
- **Visualization**: Plotly, Pandas
- **Language**: Python 3.12

---

**Built with ❤️ using LangChain + Gemini AI**
