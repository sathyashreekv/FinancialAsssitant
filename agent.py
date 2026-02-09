import streamlit as st
import yfinance as yf
import requests
import os
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.tools import tool
from langchain_core.messages import HumanMessage, ToolMessage
import json
from dotenv import load_dotenv
import pandas as pd
import plotly.graph_objects as go

load_dotenv()

# --- CONFIG ---
GEMINI_API_KEY = os.getenv("GOOGLE_API_KEY")
EXCHANGE_API_KEY = os.getenv("EXCHANGE_RATE_API_KEY")

# Country data with stock exchange locations
COUNTRY_DATA = {
    "japan": {"currency": "JPY", "indices": [{"name": "Nikkei 225", "symbol": "^N225"}], 
              "exchange": {"name": "Tokyo Stock Exchange", "lat": 35.6762, "lon": 139.7633}},
    "india": {"currency": "INR", "indices": [{"name": "Nifty 50", "symbol": "^NSEI"}, {"name": "BSE Sensex", "symbol": "^BSESN"}],
              "exchange": {"name": "Bombay Stock Exchange", "lat": 18.9292, "lon": 72.8331}},
    "usa": {"currency": "USD", "indices": [{"name": "S&P 500", "symbol": "^GSPC"}, {"name": "Dow Jones", "symbol": "^DJI"}],
            "exchange": {"name": "New York Stock Exchange", "lat": 40.7069, "lon": -74.0113}},
    "uk": {"currency": "GBP", "indices": [{"name": "FTSE 100", "symbol": "^FTSE"}],
           "exchange": {"name": "London Stock Exchange", "lat": 51.5149, "lon": -0.0931}},
    "china": {"currency": "CNY", "indices": [{"name": "Shanghai Composite", "symbol": "000001.SS"}],
              "exchange": {"name": "Shanghai Stock Exchange", "lat": 31.2304, "lon": 121.4737}},
    "south korea": {"currency": "KRW", "indices": [{"name": "KOSPI", "symbol": "^KS11"}],
                     "exchange": {"name": "Korea Exchange", "lat": 37.5665, "lon": 126.9780}},
}

# --- TOOLS ---
@tool
def get_exchange_rate(base_currency: str) -> dict:
    """Fetches exchange rates for USD, INR, GBP, EUR. Input: 3-letter currency code (e.g., 'JPY')."""
    url = f"https://v6.exchangerate-api.com/v6/{EXCHANGE_API_KEY}/latest/{base_currency.upper()}"
    try:
        res = requests.get(url).json()
        rates = res.get("conversion_rates", {})
        return {k: rates[k] for k in ["USD", "INR", "GBP", "EUR"] if k in rates}
    except Exception as e:
        return {"error": str(e)}

@tool
def get_stock_data(symbol: str) -> dict:
    """Fetches current stock index price and historical data. Example: '^N225' (Nikkei), '^NSEI' (Nifty), '^GSPC' (S&P 500)."""
    try:
        ticker = yf.Ticker(symbol)
        hist = ticker.history(period="5d")
        if not hist.empty:
            current = hist['Close'].iloc[-1]
            prev = hist['Close'].iloc[-2] if len(hist) > 1 else current
            change = ((current - prev) / prev) * 100
            return {
                "symbol": symbol,
                "current": round(current, 2),
                "change_pct": round(change, 2),
                "history": hist['Close'].tolist()[-5:]
            }
        return {"error": "No data found"}
    except Exception as e:
        return {"error": str(e)}

tools = [get_exchange_rate, get_stock_data]

# --- AGENT SETUP ---
if GEMINI_API_KEY:
    llm = ChatGoogleGenerativeAI(model="gemini-flash-latest", api_key=GEMINI_API_KEY)
    llm_with_tools = llm.bind_tools(tools)
else:
    llm_with_tools = None

def run_agent(query: str) -> dict:
    messages = [HumanMessage(content=query)]
    tool_results = {}
    
    for _ in range(5):
        response = llm_with_tools.invoke(messages)
        messages.append(response)
        
        if not response.tool_calls:
            return {"response": response.content[0].get('text', str(response.content)) if isinstance(response.content, list) else response.content, "tools": tool_results}
        
        for tool_call in response.tool_calls:
            tool_name = tool_call["name"]
            tool_args = tool_call["args"]
            selected_tool = {t.name: t for t in tools}[tool_name]
            result = selected_tool.invoke(tool_args)
            tool_results[tool_name] = result
            messages.append(ToolMessage(content=str(result), tool_call_id=tool_call["id"]))
    
    return {"response": "Max iterations reached", "tools": tool_results}

# --- STREAMLIT UI ---
st.set_page_config(page_title="Global Financial Agent", layout="wide", page_icon="🌍")

st.title("🌍 Global Financial Data Agent")
st.markdown("*Powered by LangChain + Gemini AI*")

col1, col2 = st.columns([2, 1])

with col1:
    user_input = st.text_input("🔍 Enter a country:", placeholder="Japan, India, USA, UK, China, South Korea")

with col2:
    st.metric("Framework", "LangChain")

if user_input:
    country_key = user_input.lower().strip()
    
    if not GEMINI_API_KEY or not EXCHANGE_API_KEY:
        st.error("⚠️ Please set API keys in .env file")
    elif country_key in COUNTRY_DATA:
        data = COUNTRY_DATA[country_key]
        
        with st.spinner("🔄 Fetching real-time data..."):
            try:
                # Fetch exchange rates
                rates = get_exchange_rate.invoke({"base_currency": data["currency"]})
                
                # Fetch stock data
                indices_data = []
                for idx in data["indices"]:
                    stock_info = get_stock_data.invoke({"symbol": idx["symbol"]})
                    if "error" not in stock_info:
                        indices_data.append({**idx, **stock_info})
                
                # Dashboard Layout
                st.success(f"✅ Analysis for **{user_input.title()}**")
                
                # Row 1: Currency Info
                st.subheader("💱 Currency Information")
                c1, c2, c3, c4, c5 = st.columns(5)
                c1.metric("Currency", data["currency"])
                if "error" not in rates:
                    c2.metric("→ USD", f"{rates.get('USD', 0):.4f}")
                    c3.metric("→ INR", f"{rates.get('INR', 0):.4f}")
                    c4.metric("→ GBP", f"{rates.get('GBP', 0):.4f}")
                    c5.metric("→ EUR", f"{rates.get('EUR', 0):.4f}")
                
                # Row 2: Stock Indices
                st.subheader("📈 Stock Market Indices")
                cols = st.columns(len(indices_data))
                for i, idx_data in enumerate(indices_data):
                    with cols[i]:
                        delta_color = "normal" if idx_data["change_pct"] >= 0 else "inverse"
                        st.metric(
                            idx_data["name"],
                            f"{idx_data['current']:,.2f}",
                            f"{idx_data['change_pct']:+.2f}%",
                            delta_color=delta_color
                        )
                
                # Row 3: Map and Chart
                col_map, col_chart = st.columns(2)
                
                with col_map:
                    st.subheader("📍 Stock Exchange Location")
                    exchange = data["exchange"]
                    map_df = pd.DataFrame([{"lat": exchange["lat"], "lon": exchange["lon"], "name": exchange["name"]}])
                    st.map(map_df, zoom=12)
                    st.info(f"📌 **{exchange['name']}**\n\nLat: {exchange['lat']}, Lon: {exchange['lon']}")
                
                with col_chart:
                    st.subheader("📊 Index Trend (5 Days)")
                    if indices_data and "history" in indices_data[0]:
                        fig = go.Figure()
                        for idx_data in indices_data:
                            fig.add_trace(go.Scatter(
                                y=idx_data["history"],
                                mode='lines+markers',
                                name=idx_data["name"],
                                line=dict(width=3)
                            ))
                        fig.update_layout(height=300, margin=dict(l=0, r=0, t=0, b=0), showlegend=True)
                        st.plotly_chart(fig, use_container_width=True)
                
                # Row 4: AI Summary
                st.subheader("🤖 AI Analysis")
                with st.spinner("Generating AI insights..."):
                    query = f"Provide a brief financial summary for {user_input} including currency {data['currency']} and stock indices."
                    result = run_agent(query)
                    st.markdown(result["response"])
                    
            except Exception as e:
                if "RESOURCE_EXHAUSTED" in str(e):
                    st.error("⚠️ API quota exceeded. Please wait or upgrade your plan.")
                else:
                    st.error(f"❌ Error: {str(e)}")
    else:
        st.warning("⚠️ Country not supported. Try: Japan, India, USA, UK, China, South Korea")

st.divider()
st.caption("🔧 Tools: Yahoo Finance | ExchangeRate-API | LangChain | Gemini AI")
