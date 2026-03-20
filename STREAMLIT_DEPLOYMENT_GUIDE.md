# Streamlit Cloud Deployment Guide

## 📋 Prerequisites

1. **GitHub Account**: You need a GitHub account to deploy on Streamlit Cloud
2. **Git Repository**: Your app files must be in a GitHub repository
3. **Streamlit Cloud Account**: Sign up at [share.streamlit.io](https://share.streamlit.io)

## 📁 Required Files (Already Present)

✅ `streamlit_app.py` - Your main application file
✅ `streamlit_requirements.txt` - Python dependencies (renamed to `requirements.txt` for deployment)

## 🚀 Step-by-Step Deployment Instructions

### Step 1: Prepare Your Repository

1. **Rename requirements file** (Streamlit Cloud expects `requirements.txt`):
   ```bash
   # In your terminal, run:
   mv streamlit_requirements.txt requirements.txt
   ```
   OR manually rename the file from `streamlit_requirements.txt` to `requirements.txt`

2. **Initialize Git repository** (if not already done):
   ```bash
   git init
   git add .
   git commit -m "Initial commit - Streamlit app"
   ```

3. **Create a GitHub repository**:
   - Go to [github.com](https://github.com)
   - Click "New repository"
   - Name it (e.g., "industry-resource-dashboard")
   - Don't initialize with README (you already have files)
   - Click "Create repository"

4. **Push to GitHub**:
   ```bash
   git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git
   git branch -M main
   git push -u origin main
   ```

### Step 2: Deploy on Streamlit Cloud

1. **Go to Streamlit Cloud**:
   - Visit [share.streamlit.io](https://share.streamlit.io)
   - Click "Sign in with GitHub"
   - Authorize Streamlit Cloud to access your GitHub account

2. **Create New App**:
   - Click "New app" button
   - Select your repository from the dropdown
   - Choose the branch (usually `main`)
   - Set the main file path: `streamlit_app.py`
   - Click "Deploy!"

3. **Wait for Deployment**:
   - Streamlit Cloud will install dependencies and start your app
   - This usually takes 2-5 minutes
   - You'll see logs in real-time

4. **Access Your App**:
   - Once deployed, you'll get a URL like: `https://YOUR_USERNAME-YOUR_REPO_NAME.streamlit.app`
   - Share this URL with anyone!

## 🔧 Optional: Add .gitignore

Create a `.gitignore` file to exclude unnecessary files:

```
# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
env/
venv/
.venv

# IDE
.vscode/
.idea/
*.swp
*.swo

# OS
.DS_Store
Thumbs.db

# Streamlit
.streamlit/secrets.toml
```

## 📝 Configuration Options

### Custom Domain (Optional)
- In Streamlit Cloud settings, you can add a custom domain
- Requires DNS configuration

### Secrets Management (If Needed)
If your app needs API keys or secrets:
1. Go to your app settings in Streamlit Cloud
2. Click "Secrets"
3. Add secrets in TOML format:
   ```toml
   [api]
   key = "your-api-key"
   ```
4. Access in code: `st.secrets["api"]["key"]`

### App Settings
- **Python version**: Automatically detected (3.9+ recommended)
- **Resources**: Free tier includes 1 GB RAM
- **Sleep mode**: Apps sleep after inactivity (free tier)

## 🐛 Troubleshooting

### Common Issues:

1. **Import Errors**:
   - Ensure all dependencies are in `requirements.txt`
   - Check package versions are compatible

2. **File Not Found**:
   - Verify file paths are relative to the repository root
   - Check file names match exactly (case-sensitive)

3. **App Crashes**:
   - Check logs in Streamlit Cloud dashboard
   - Test locally first: `streamlit run streamlit_app.py`

4. **Slow Loading**:
   - Optimize data loading
   - Use `@st.cache_data` for expensive operations

## 🔄 Updating Your App

After deployment, any push to your GitHub repository will automatically trigger a redeployment:

```bash
# Make changes to your code
git add .
git commit -m "Update dashboard features"
git push
```

Streamlit Cloud will detect the changes and redeploy automatically!

## 📊 Your App Features

Your deployed app includes:
- ✅ Interactive resource hours dashboard
- ✅ Actual vs Forecasted comparison
- ✅ Utilization percentage tracking
- ✅ Month filtering
- ✅ Key metrics display
- ✅ Insights analysis
- ✅ CSV export functionality
- ✅ Responsive design

## 🎉 Next Steps

1. Share your app URL with stakeholders
2. Monitor usage in Streamlit Cloud dashboard
3. Collect feedback and iterate
4. Consider upgrading to paid tier for:
   - No sleep mode
   - More resources
   - Custom branding
   - Priority support

## 📚 Resources

- [Streamlit Documentation](https://docs.streamlit.io)
- [Streamlit Cloud Docs](https://docs.streamlit.io/streamlit-community-cloud)
- [Streamlit Forum](https://discuss.streamlit.io)
- [GitHub Help](https://docs.github.com)

---

**Need Help?** Contact Streamlit support or check the community forum!