# Setup Guide

This guide will help you set up the Astound Google Review Tracker for local development or production deployment.

## Prerequisites

Before you begin, ensure you have:

1. **Node.js** (v14 or higher)
   ```bash
   node --version
   ```

2. **Git**
   ```bash
   git --version
   ```

3. **Netlify CLI** (for deployment)
   ```bash
   npm install -g netlify-cli
   ```

4. **API Keys**:
   - Yext API key (from Yext dashboard)
   - Google Maps API key (from Google Cloud Console)

## Step 1: Clone the Repository

```bash
git clone https://github.com/ziowm/Astound-Google-Review-Tracker.git
cd Astound-Google-Review-Tracker
```

## Step 2: Configure API Keys

### Option A: Environment Variables (Recommended)

Create a `.env` file in the project root:

```bash
touch .env
```

Add your API keys:

```env
YEXT_API_KEY=your_yext_api_key_here
GOOGLE_MAPS_API_KEY=your_google_maps_api_key_here
```

### Option B: Direct Configuration (Local Development Only)

**⚠️ WARNING: Never commit files with real API keys to Git!**

1. **Update `dynamic.js`**:
   ```javascript
   // Line 2-3
   const YEXT_API_KEY = "your_actual_yext_api_key";
   ```

2. **Update `competitors.js`**:
   ```javascript
   // Line 4
   const GOOGLE_MAPS_API_KEY = "your_actual_google_maps_api_key";
   ```

## Step 3: Obtain API Keys

### Yext API Key

1. Log in to [Yext Dashboard](https://www.yext.com/)
2. Navigate to **Account Settings** → **API Access**
3. Click **Generate New API Key**
4. Copy the key and save it securely
5. Ensure the key has access to:
   - Reviews API
   - Entities API

### Google Maps API Key

1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Create a new project or select existing
3. Enable the following APIs:
   - **Places API**
   - **Maps JavaScript API**
4. Navigate to **Credentials**
5. Click **Create Credentials** → **API Key**
6. Copy the key
7. (Optional) Restrict the key:
   - Set HTTP referrers (websites)
   - Limit to Places API only

## Step 4: Test Locally

### Simple Method (No Server Required)

1. Open `index.html` directly in your browser:
   ```bash
   open index.html
   # or
   google-chrome index.html
   ```

2. Check the browser console for any errors

### With Local Server (Recommended)

1. Install a simple HTTP server:
   ```bash
   npm install -g http-server
   ```

2. Start the server:
   ```bash
   http-server -p 8080
   ```

3. Open in browser:
   ```
   http://localhost:8080
   ```

## Step 5: Deploy to Netlify

### Method 1: Netlify CLI

1. **Login to Netlify**:
   ```bash
   netlify login
   ```

2. **Initialize site**:
   ```bash
   netlify init
   ```

3. **Set environment variables**:
   ```bash
   netlify env:set YEXT_API_KEY "your_yext_api_key"
   netlify env:set GOOGLE_MAPS_API_KEY "your_google_maps_api_key"
   ```

4. **Deploy**:
   ```bash
   netlify deploy --prod
   ```

### Method 2: Netlify Dashboard

1. Go to [Netlify Dashboard](https://app.netlify.com/)
2. Click **Add new site** → **Import an existing project**
3. Connect your GitHub repository
4. Configure build settings:
   - **Build command**: (leave empty)
   - **Publish directory**: `.`
5. Add environment variables:
   - Go to **Site settings** → **Environment variables**
   - Add `YEXT_API_KEY`
   - Add `GOOGLE_MAPS_API_KEY`
6. Click **Deploy site**

## Step 6: Configure Serverless Function

The Netlify Function proxies API requests to keep keys secure.

### Verify Function Deployment

1. Check Netlify Functions tab in dashboard
2. Ensure `yext-proxy` function is deployed
3. Test the function:
   ```bash
   curl https://your-site.netlify.app/.netlify/functions/yext-proxy?entityId=3339612&maxDate=2024-11-01
   ```

### Update Function Code (if needed)

Edit `serverless-function/yext-proxy.js`:

```javascript
exports.handler = async (event) => {
  const { entityId, maxDate } = event.queryStringParameters;
  const YEXT_API_KEY = process.env.YEXT_API_KEY;
  
  // ... rest of function code
};
```

## Step 7: Verify Deployment

1. **Check Dashboard Loads**:
   - Visit your deployed URL
   - Verify regions are displayed
   - Check that data is loading (spinner should appear)

2. **Inspect Network Tab**:
   - Open browser DevTools (F12)
   - Go to Network tab
   - Refresh page
   - Verify API calls to Netlify Function
   - Check for 200 status codes

3. **Test Competitor Data**:
   - Scroll to right side of dashboard
   - Verify competitor ratings are displayed
   - Check that ratings have color coding

## Troubleshooting

### Issue: "API key not found"

**Solution**:
- Verify `.env` file exists and has correct keys
- Check environment variables in Netlify dashboard
- Ensure no extra spaces in key values

### Issue: "CORS error"

**Solution**:
- Ensure requests go through Netlify Function
- Check `PROXY_URL` in `dynamic.js` points to your Netlify site
- Verify function is deployed

### Issue: "No data loading"

**Solution**:
- Check browser console for errors
- Verify Yext API key has correct permissions
- Test API key directly:
  ```bash
  curl "https://api.yextapis.com/v2/accounts/YOUR_ACCOUNT/reviews?api_key=YOUR_KEY&v=20240101"
  ```

### Issue: "Ratings show as '-'"

**Solution**:
- Entity may not have reviews for that time period
- Verify `entityId` is correct in `dynamic.js`
- Check Yext dashboard for data availability

### Issue: "Function timeout"

**Solution**:
- Increase Netlify Function timeout in `netlify.toml`:
  ```toml
  [functions]
    timeout = 30
  ```
- Reduce number of concurrent API calls
- Implement caching

## Security Checklist

Before deploying to production:

- [ ] API keys are stored as environment variables
- [ ] `.env` file is in `.gitignore`
- [ ] No API keys in committed code
- [ ] Serverless function is working
- [ ] API keys have appropriate restrictions
- [ ] HTTPS is enabled (automatic with Netlify)
- [ ] Rate limiting is configured

## Next Steps

After successful setup:

1. **Customize Regions**: Edit `dynamic.js` to add/remove locations
2. **Update Competitors**: Modify `competitors.js` with current competitor data
3. **Adjust Styling**: Edit CSS in `index.html` for branding
4. **Add Features**: Implement export, alerts, or analytics
5. **Monitor Usage**: Check Netlify analytics and API quotas

## Support

For issues or questions:
- Check browser console for errors
- Review Netlify Function logs
- Verify API key permissions
- Contact development team

---

**Setup Complete!** 🎉

Your Astound Google Review Tracker should now be running successfully.
