# Astound Google Review Tracker

> **Note**: This is a demonstration copy of the original project with API keys removed for security. The production version with live data is deployed on Google Cloud Platform and Netlify for Astound Broadband and can be accessed at [moizgoogle.netlify.app](https://moizgoogle.netlify.app).

A real-time analytics dashboard for tracking and analyzing Google Reviews across multiple Astound Broadband retail locations. The platform aggregates review data from the Yext API and provides comprehensive regional performance metrics with competitor benchmarking.

## Overview

This web application provides Astound Broadband management with actionable insights into customer satisfaction across 50+ retail locations spanning 7 regions (Texas, Illiana, West Coast, Massachusetts, DC/Maryland, Pennsylvania/New Jersey, and New York). The dashboard tracks monthly Google review ratings from October 2024 onwards and compares performance against major competitors (Xfinity, Spectrum, Verizon, AT&T).

## Features

### Core Functionality
- **Real-time Data Fetching**: Integrates with Yext API to retrieve current Google review ratings
- **Multi-Region Dashboard**: Organized view of 7 geographic regions with 50+ locations
- **Historical Tracking**: Monthly rating trends from October 2024 to present
- **Competitor Benchmarking**: Side-by-side comparison with major ISP competitors
- **Interactive Visualizations**: Dynamic charts using Chart.js for trend analysis
- **Responsive Design**: Mobile-friendly interface with gradient styling

### Technical Features
- **Serverless Architecture**: Netlify Functions proxy for secure API access
- **Color-Coded Ratings**: Visual indicators for performance levels
  - Excellent (4.0+): Green
  - Good (3.0-3.9): Yellow
  - Fair (2.5-2.9): Orange
  - Poor (< 2.5): Red
- **Automatic Monthly Refresh**: Checks for new data at the start of each month
- **Synchronized Scrolling**: Fixed columns with scrollable monthly data

## Project Structure

```
.
├── index.html              # Main dashboard page
├── dynamic.js              # Core data fetching and rendering logic
├── competitors.js          # Competitor data and Google Maps integration
├── deploy.sh               # Deployment script
├── Dockerfile              # Container configuration
├── netlify.toml            # Netlify deployment configuration
├── package.json            # Node.js dependencies
├── .dockerignore           # Docker ignore rules
├── .gitignore              # Git ignore rules
├── cloud-function/         # Google Cloud Function (alternative deployment)
├── serverless-function/    # Netlify serverless function for API proxy
└── netlify/                # Netlify configuration files
```

## Technology Stack

### Frontend
- **HTML5**: Semantic markup with modern CSS Grid/Flexbox
- **Vanilla JavaScript**: No framework dependencies for optimal performance
- **Chart.js**: Interactive data visualizations
- **CSS3**: Gradient backgrounds, animations, responsive design

### Backend/Infrastructure
- **Netlify Functions**: Serverless API proxy to secure API keys
- **Yext API**: Source of Google review data
- **Google Maps API**: Competitor location data
- **Docker**: Containerization for consistent deployment

### APIs Used
- **Yext Reviews API**: Fetches Google review ratings by location and date
- **Google Maps Places API**: Retrieves competitor ratings and locations

## Setup and Installation

### Prerequisites
- Node.js 14+ (for local development)
- Netlify account (for deployment)
- Yext API key
- Google Maps API key

### Local Development

1. **Clone the repository**
   ```bash
   git clone https://github.com/ziowm/Astound-Google-Review-Tracker.git
   cd Astound-Google-Review-Tracker
   ```

2. **Configure API Keys**
   
   Create a `.env` file in the root directory:
   ```env
   YEXT_API_KEY=your_yext_api_key_here
   GOOGLE_MAPS_API_KEY=your_google_maps_api_key_here
   ```

3. **Update JavaScript files**
   
   Replace placeholders in `dynamic.js`:
   ```javascript
   const YEXT_API_KEY = process.env.YEXT_API_KEY || "YOUR_YEXT_API_KEY_HERE";
   ```
   
   Replace placeholders in `competitors.js`:
   ```javascript
   const GOOGLE_MAPS_API_KEY = process.env.GOOGLE_MAPS_API_KEY || "YOUR_GOOGLE_MAPS_API_KEY_HERE";
   ```

4. **Open in browser**
   ```bash
   open index.html
   ```

### Netlify Deployment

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
   netlify deploy --prod
   ```

4. **Set Environment Variables**
   
   In Netlify dashboard:
   - Go to Site Settings → Environment Variables
   - Add `YEXT_API_KEY`
   - Add `GOOGLE_MAPS_API_KEY`

### Docker Deployment

1. **Build Docker image**
   ```bash
   docker build -t astound-review-tracker .
   ```

2. **Run container**
   ```bash
   docker run -p 8080:80 \
     -e YEXT_API_KEY=your_key \
     -e GOOGLE_MAPS_API_KEY=your_key \
     astound-review-tracker
   ```

## Usage

### Dashboard Navigation

1. **Main Dashboard** (`index.html`)
   - View all regions and locations
   - Scroll horizontally to see monthly trends
   - Click region headers to view detailed graphs

2. **Regional Graphs**
   - Click any region name to see trend visualization
   - Compare location performance within a region
   - Analyze month-over-month changes

3. **Competitor Comparison**
   - Fixed right column shows competitor ratings
   - Compare Astound performance against industry benchmarks
   - Identify competitive advantages and gaps

### Data Interpretation

**Rating Thresholds:**
- **4.0+**: Excellent performance, exceeding customer expectations
- **3.0-3.9**: Good performance, meeting customer expectations
- **2.5-2.9**: Fair performance, room for improvement
- **< 2.5**: Poor performance, requires immediate attention

**Regional Averages:**
- Calculated from all locations within a region
- Excludes locations with no ratings ("-")
- Updated automatically as new data is fetched

## API Integration

### Yext API

The application uses the Yext Reviews API to fetch Google review data:

```javascript
// Endpoint structure
GET https://api.yextapis.com/v2/accounts/{accountId}/reviews
  ?api_key={YEXT_API_KEY}
  &v={YEXT_API_VERSION}
  &entityId={entityId}
  &maxDate={YYYY-MM-DD}
```

**Parameters:**
- `entityId`: Unique identifier for each Astound location
- `maxDate`: Fetch ratings up to this date (for historical data)
- `api_key`: Authentication token

### Serverless Function Proxy

To secure API keys, requests are proxied through a Netlify Function:

```javascript
// Client-side request
const response = await fetch('/.netlify/functions/yext-proxy?entityId=123&maxDate=2024-11-01');
```

The serverless function adds the API key server-side, preventing exposure in client code.

## Data Structure

### Regions Object

```javascript
REGIONS = {
  'Texas': {
    manager: 'Mike Carrosquilla',
    locations: [
      {
        address: '2401 E Interstate 20',
        city: 'Odessa',
        state: 'TX',
        zip: '79766',
        entityId: '3339612'
      },
      // ... more locations
    ],
    competitors: {
      xfinity: 3.1,
      spectrum: 3.1,
      verizon: 3.8,
      att: 4.2
    }
  },
  // ... more regions
}
```

### Location Coverage

- **Texas**: 11 locations
- **Illiana**: 2 locations (Chicago, Evansville)
- **West Coast**: 21 locations (CA, OR, WA)
- **Massachusetts**: 3 locations
- **DC / Maryland**: 2 locations
- **Pennsylvania / New Jersey**: 3 locations
- **New York**: 3 locations

**Total**: 45 physical locations + 5 serviceable areas = 50 tracked entities

## Performance Optimization

### Caching Strategy
- Monthly data cached in `localStorage`
- Automatic refresh at the start of each month
- Reduces API calls and improves load times

### Rate Limiting
- 100ms delay between API requests
- Prevents hitting Yext API rate limits
- Ensures smooth data loading

### Lazy Loading
- Data fetched progressively by region
- Loading spinner indicates progress
- Prevents blocking UI during data fetch

## Troubleshooting

### Common Issues

**Issue**: "No data displayed"
- **Solution**: Check API keys are correctly configured
- Verify Yext API key has access to review data
- Check browser console for error messages

**Issue**: "CORS errors"
- **Solution**: Ensure requests go through Netlify Function proxy
- Verify serverless function is deployed
- Check Netlify Function logs

**Issue**: "Ratings show as '-'"
- **Solution**: Entity may not have reviews for that month
- Verify `entityId` is correct in `dynamic.js`
- Check Yext dashboard for data availability

**Issue**: "Competitor ratings not loading"
- **Solution**: Verify Google Maps API key is valid
- Check API key has Places API enabled
- Ensure billing is enabled on Google Cloud project

## Security Considerations

### API Key Protection
- ✅ API keys stored as environment variables
- ✅ Serverless function proxy prevents client-side exposure
- ✅ `.gitignore` prevents accidental key commits
- ✅ Placeholder values in public repository

### Best Practices
1. Never commit API keys to version control
2. Use environment variables for all sensitive data
3. Rotate API keys periodically
4. Monitor API usage for anomalies
5. Implement rate limiting on serverless functions

## Future Enhancements

### Planned Features
- [ ] Export data to CSV/Excel
- [ ] Email alerts for rating drops
- [ ] Predictive analytics using ML
- [ ] Customer sentiment analysis from review text
- [ ] Mobile app version
- [ ] Real-time notifications
- [ ] Custom date range selection
- [ ] Store-level drill-down with individual reviews

### Technical Improvements
- [ ] Implement Redis caching for API responses
- [ ] Add unit tests with Jest
- [ ] Set up CI/CD pipeline
- [ ] Implement GraphQL for more efficient data fetching
- [ ] Add authentication for internal use only

## Contributing

This is a proprietary project for Astound Broadband. External contributions are not accepted.

## License

Proprietary - All rights reserved by Astound Broadband

## Author

**Moiz Uddin**
- GitHub: [@ziowm](https://github.com/ziowm)
- Project: Astound Google Review Tracker

## Acknowledgments

- Astound Broadband management for project requirements
- Yext for providing review data API
- Chart.js for visualization library
- Netlify for serverless infrastructure

## Support

For issues or questions, please contact the development team or open an issue in the repository.

---

**Last Updated**: November 2024  
**Version**: 1.0.0  
**Status**: Production
