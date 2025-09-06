# AI ADR Compliance Checker

A web application that analyzes Architecture Decision Records (ADRs) for compliance with architectural principles using AI.

## Project Structure

```
ai-adr-check/
├── api/                          # FastAPI backend service
│   ├── venv/                     # Python virtual environment
│   ├── main.py                   # FastAPI application entry point
│   ├── models.py                 # Pydantic data models
│   ├── response_formatter.py     # Response formatting utilities
│   ├── requirements.txt          # Python dependencies
│   ├── architecture-principles.md # Architecture principles reference
│   ├── adr_requirements.md       # ADR requirements specification
│   ├── prompt_template.txt       # AI prompt template
│   └── .env                     # Environment variables (create this)
├── web/                         # React frontend application
│   ├── public/                  # Static assets
│   ├── src/                     # React source code
│   │   ├── App.tsx             # Main React component
│   │   ├── App.css             # Application styles
│   │   └── ...                 # Other React files
│   ├── package.json            # Node.js dependencies
│   └── package-lock.json       # Dependency lock file
└── README.md                   # This file
```

## Architecture Overview

### Backend (API)
- **Technology**: FastAPI (Python)
- **Purpose**: Processes uploaded ADR files and analyzes them using Claude AI
- **Key Features**:
  - File upload handling (supports .txt, .md, .doc, .docx, .pdf)
  - Integration with Anthropic's Claude AI model
  - Architecture principles validation
  - Markdown response generation

### Frontend (Web)
- **Technology**: React with TypeScript
- **Purpose**: User interface for uploading files and displaying analysis results
- **Key Features**:
  - Drag-and-drop file upload
  - Real-time analysis results
  - Markdown rendering with syntax highlighting
  - Responsive dark theme design

## Prerequisites

- **Python 3.8+**
- **Node.js 16+**
- **npm or yarn**
- **Anthropic API Key** (for Claude AI access)

## Setup Instructions

### 1. Environment Setup

Create a `.env` file in the `api/` directory:

```bash
ANTHROPIC_API_KEY=your_anthropic_api_key_here
```

### 2. Backend Setup

Navigate to the API directory and set up the Python environment:

```bash
cd api

# Activate the existing virtual environment
source venv/bin/activate

# Install dependencies (if needed)
pip install -r requirements.txt
```

### 3. Frontend Setup

Navigate to the web directory and install dependencies:

```bash
cd web

# Install Node.js dependencies
npm install
```

## Running the Application

### Start Backend API

```bash
cd api

# Activate virtual environment
source venv/bin/activate

# Start the FastAPI server
python main.py
```

The API will be available at: `http://localhost:8000`

### Start Frontend Application

In a new terminal window:

```bash
cd web

# Start the React development server
npm start
```

The web application will be available at: `http://localhost:3000`

## Usage

1. **Open the application** in your browser at `http://localhost:3000`
2. **Upload an ADR file** using the file input (supports .txt, .md, .doc, .docx, .pdf)
3. **Click "Check ADR"** to analyze the document
4. **View the results** in formatted markdown showing:
   - Compliance status and score
   - Architecture principles analysis
   - Feedback and recommendations
   - Non-functional requirements assessment

## API Endpoints

### `POST /check-adr`
- **Description**: Analyzes an uploaded ADR file
- **Parameters**: 
  - `file`: Uploaded file (multipart/form-data)
- **Response**: Markdown-formatted analysis results
- **Content-Type**: `text/plain`

## Development Notes

### Backend
- Uses Claude 3.7 Sonnet model for AI analysis
- Implements structured prompting with architecture principles
- Handles various file formats for ADR input
- CORS enabled for frontend communication

### Frontend
- Built with React 18 and TypeScript
- Uses `react-markdown` for rendering analysis results
- Implements responsive design with CSS Grid/Flexbox
- Dark theme optimized for readability

## Troubleshooting

### Common Issues

1. **API Key Error**: Ensure your Anthropic API key (ANTHROPIC_API_KEY) is correctly set in `.env`
2. **Port Conflicts**: 
   - API default port: 8000
   - Frontend default port: 3000
3. **CORS Issues**: The API is configured to allow requests from `http://localhost:3000`
4. **Python Environment**: Make sure to activate the virtual environment before running the API

### Logs and Debugging

- Backend logs are printed to console when running `python main.py`
- Frontend development server provides hot reloading and error messages
- Use browser developer tools for frontend debugging

## Contributing

1. Follow existing code style and structure
2. Test both backend and frontend functionality
3. Update documentation for any new features
4. Ensure all dependencies are properly listed in requirements files