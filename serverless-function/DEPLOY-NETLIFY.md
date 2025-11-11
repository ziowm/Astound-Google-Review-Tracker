# Deploy Yext API Proxy to Netlify (Easiest Option)

## Why Netlify?
- **FREE for hobby projects**
- Super simple deployment from GitHub
- Automatic HTTPS
- Built-in CI/CD
- No credit card required for free tier

## Deployment Steps

### Option A: Deploy via Netlify UI (Recommended - No CLI needed)

1. **Sign up for Netlify**
   - Go to https://www.netlify.com/
   - Sign up with GitHub account

2. **Create a new repository**
   - Create a new GitHub repository called `yext-proxy-app`
   - Push these files to it:
     ```
     yext-proxy-app/
     ├── index.html (your current index.html)
     ├── dynamic.js (modified - see below)
     ├── netlify.toml
     ├── package.json
     └── netlify/
         └── functions/
             └── yext-proxy.js
     ```

3. **Connect to Netlify**
   - In Netlify dashboard, click "Add new site" → "Import an existing project"
   - Choose GitHub and authorize
   - Select your `yext-proxy-app` repository
   - Click "Deploy site"

4. **Get your function URL**
   - After deployment, your site will be at: `https://[random-name].netlify.app`
   - Your API proxy will be at: `https://[random-name].netlify.app/.netlify/functions/yext-proxy`
   - You can customize the domain in Netlify settings

5. **Test the function**
   ```bash
   curl "https://[your-site].netlify.app/.netlify/functions/yext-proxy?entityId=3339612&maxDate=2024-10-01"
   ```

### Option B: Deploy via Netlify CLI

1. **Install Netlify CLI**
   ```bash
   npm install -g netlify-cli
   ```

2. **Login to Netlify**
   ```bash
   netlify login
   ```

3. **Deploy**
   ```bash
   cd /path/to/serverless-function
   netlify deploy --prod
   ```

## Update Your dynamic.js

Replace the `fetchRating` function in `dynamic.js`:

```javascript
async function fetchRating(entityId, maxDate) {
    if (!entityId || entityId === '') {
        console.log('No entity ID provided');
        return null;
    }

    // Use your Netlify function URL (REPLACE WITH YOUR ACTUAL URL)
    const PROXY_URL = 'https://your-site-name.netlify.app/.netlify/functions/yext-proxy';

    const params = new URLSearchParams({
        entityId: entityId,
        maxDate: maxDate
    });

    const url = `${PROXY_URL}?${params}`;
    console.log(`Fetching: ${url}`);

    try {
        const response = await fetch(url);
        const data = await response.json();
        console.log(`Response for ${entityId} on ${maxDate}:`, data);

        if (data && data.response && data.response.averageRating !== undefined) {
            return data.response.averageRating.toFixed(1);
        }
        return null;
    } catch (error) {
        console.error(`Error fetching rating for entity ${entityId}:`, error);
        return null;
    }
}
```

## Repository Structure

Your GitHub repository should look like:
```
yext-proxy-app/
├── index.html              # Your dashboard HTML
├── dynamic.js              # Modified JS with proxy URL
├── netlify.toml            # Netlify configuration
├── package.json            # Node dependencies
└── netlify/
    └── functions/
        └── yext-proxy.js   # Serverless function
```

## Cost
**100% FREE** for:
- 100GB bandwidth/month
- 300 build minutes/month
- Unlimited sites
- 125K serverless function invocations/month

This is MORE than enough for your dashboard!

## Environment Variables (Optional - More Secure)

To hide your API key:

1. In Netlify dashboard → Site settings → Environment variables
2. Add variable:
   - Key: `YEXT_API_KEY`
   - Value: `a4b10ee786fe9d7a47d8432c947220d8`

The function will automatically use it (see line 27 in yext-proxy.js).

## Troubleshooting

1. **Function not found**: Check that `netlify.toml` is in the root directory
2. **Build fails**: Run `npm install` locally first to verify package.json
3. **CORS errors**: Check that headers in yext-proxy.js include your domain
4. **Function timeout**: Netlify functions have 10s timeout on free tier (sufficient for API calls)

## Advantages over Google Cloud Functions

- ✅ No credit card required
- ✅ Simpler deployment (GitHub integration)
- ✅ Automatic redeployment on git push
- ✅ Better free tier for small projects
- ✅ Includes static site hosting
