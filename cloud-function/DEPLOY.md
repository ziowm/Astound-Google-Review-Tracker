# Deploy Yext API Proxy to Google Cloud Functions

## Prerequisites
1. Google Cloud account with billing enabled
2. Google Cloud SDK installed (gcloud CLI)

## Deployment Steps

### 1. Install Google Cloud SDK (if not already installed)
```bash
# macOS
brew install google-cloud-sdk

# Or download from: https://cloud.google.com/sdk/docs/install
```

### 2. Initialize and authenticate
```bash
gcloud init
gcloud auth login
```

### 3. Create a new project (or use existing)
```bash
# Create new project
gcloud projects create yext-proxy-project --name="Yext API Proxy"

# Set as active project
gcloud config set project yext-proxy-project

# Enable required APIs
gcloud services enable cloudfunctions.googleapis.com
gcloud services enable cloudbuild.googleapis.com
```

### 4. Deploy the Cloud Function
```bash
# Navigate to the cloud-function directory
cd /path/to/cloud-function

# Deploy (using Python 3.11)
gcloud functions deploy yext-proxy \
  --runtime python311 \
  --trigger-http \
  --allow-unauthenticated \
  --entry-point yext_proxy \
  --region us-central1 \
  --max-instances 10
```

### 5. Get your function URL
After deployment completes, you'll see output like:
```
httpsTrigger:
  url: https://us-central1-yext-proxy-project.cloudfunctions.net/yext-proxy
```

**Save this URL!** You'll need it for your JavaScript code.

### 6. Test the function
```bash
curl "https://us-central1-yext-proxy-project.cloudfunctions.net/yext-proxy?entityId=3339612&maxDate=2024-10-01"
```

## Update Your JavaScript Code

In `dynamic.js`, replace the `fetchRating` function:

```javascript
async function fetchRating(entityId, maxDate) {
    if (!entityId || entityId === '') {
        console.log('No entity ID provided');
        return null;
    }

    // Use your Cloud Function URL
    const PROXY_URL = 'https://us-central1-yext-proxy-project.cloudfunctions.net/yext-proxy';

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

## Cost Estimation

Google Cloud Functions pricing (as of 2024):
- **First 2 million invocations/month**: FREE
- After that: $0.40 per million invocations
- Compute time: Minimal cost for simple API calls

For typical usage (loading the dashboard a few times per day), you'll stay within the free tier.

## Monitoring

View logs:
```bash
gcloud functions logs read yext-proxy --region us-central1
```

## Updating the Function

To redeploy after changes:
```bash
gcloud functions deploy yext-proxy \
  --runtime python311 \
  --trigger-http \
  --allow-unauthenticated \
  --entry-point yext_proxy \
  --region us-central1 \
  --max-instances 10
```

## Security Notes

⚠️ **IMPORTANT**: The API key is currently hardcoded in the Cloud Function. For production:

1. Use Secret Manager:
```bash
# Store API key in Secret Manager
echo -n "a4b10ee786fe9d7a47d8432c947220d8" | \
  gcloud secrets create yext-api-key --data-file=-

# Update function to use secret (requires code changes)
```

2. Or set as environment variable during deployment:
```bash
gcloud functions deploy yext-proxy \
  --runtime python311 \
  --trigger-http \
  --allow-unauthenticated \
  --entry-point yext_proxy \
  --region us-central1 \
  --set-env-vars YEXT_API_KEY=a4b10ee786fe9d7a47d8432c947220d8
```

## Troubleshooting

1. **Function not accessible**: Check that `--allow-unauthenticated` was set
2. **CORS errors**: Verify the function returns proper CORS headers
3. **Timeout errors**: Increase timeout with `--timeout=60s`
4. **Rate limiting**: Adjust `--max-instances` parameter
