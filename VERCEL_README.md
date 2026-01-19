# Document Converter Pro - Vercel Version

A lightweight version of the document converter that works within Vercel's size limitations by connecting to external processing services.

## Architecture

This version separates the UI/frontend from the heavy processing components:

- **Vercel Frontend**: Handles file uploads and displays results
- **External Services**: Handle the actual OCR and conversion processing

## Deployment to Vercel

### Prerequisites
- Node.js installed
- Vercel CLI installed (`npm i -g vercel`)

### Steps

1. **Install Dependencies**
   ```bash
   npm install
   ```

2. **Deploy to Vercel**
   ```bash
   vercel --prod
   ```

3. **Configure Environment Variables** (in Vercel Dashboard)
   - Add your external OCR service URL
   - Add your external conversion service URL

## How It Works

1. User uploads a PDF or Excel file via the web interface
2. The frontend sends the file to external processing services
3. Processing services handle the OCR or conversion
4. Processed files are returned to the user

## Components

- `api/index.py`: Main API handler for file uploads
- `vercel.json`: Vercel configuration
- `package.json`: Node.js dependencies (minimal)
- `vercel_requirements.txt`: Python dependencies (minimal)

## Limitations

This is a lightweight frontend that connects to external services. In a real implementation, you would need:

1. An external OCR service (like your Hugging Face Space or a dedicated server)
2. An external Excel-to-CSV conversion service
3. Proper API endpoints and authentication between services

## Scaling

To scale this solution:
1. Deploy the heavy processing components to a service that supports large dependencies (like Hugging Face, Railway, or PythonAnywhere)
2. Connect this frontend to your external services
3. Add caching and queue management as needed