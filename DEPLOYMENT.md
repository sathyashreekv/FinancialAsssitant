# Deployment Guide

## Step 1: Push to GitHub

1. **Initialize Git** (if not already done):
```bash
cd C:\Users\sathy\Downloads\MCP
git init
```

2. **Add files**:
```bash
git add .
git commit -m "Initial commit: Global Financial Agent"
```

3. **Create GitHub repository**:
   - Go to https://github.com/new
   - Name: `global-financial-agent`
   - Don't initialize with README (you already have one)
   - Click "Create repository"

4. **Push to GitHub**:
```bash
git remote add origin https://github.com/YOUR_USERNAME/global-financial-agent.git
git branch -M main
git push -u origin main
```

## Step 2: Deploy on Streamlit Cloud

1. **Go to Streamlit Cloud**:
   - Visit https://share.streamlit.io/
   - Sign in with GitHub

2. **Deploy App**:
   - Click "New app"
   - Select your repository: `global-financial-agent`
   - Main file path: `agent.py`
   - Click "Deploy"

3. **Add Secrets** (Important!):
   - In Streamlit Cloud dashboard, click your app
   - Go to "Settings" → "Secrets"
   - Add your API keys in TOML format:
   ```toml
   GOOGLE_API_KEY = "your_gemini_api_key"
   EXCHANGE_RATE_API_KEY = "your_exchange_rate_api_key"
   ```
   - Click "Save"

4. **Wait for deployment** (2-3 minutes)

5. **Your app is live!** 🎉
   - URL will be: `https://YOUR_USERNAME-global-financial-agent.streamlit.app`

## Troubleshooting

- If deployment fails, check the logs in Streamlit Cloud
- Make sure `requirements.txt` is in the root directory
- Verify API keys are correctly set in Secrets

## Update Your App

To update after making changes:
```bash
git add .
git commit -m "Update description"
git push
```

Streamlit Cloud will automatically redeploy!
