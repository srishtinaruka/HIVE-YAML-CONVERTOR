# Flipkart Agent - HIVE to YAML convertor

A full-stack application for converting hive queries to YAML config files that can be executed by Cerebrum ETL engine, using AI agents. The system consists of a FastAPI backend with OpenAI integration and a React frontend with a clean chat interface.

## Project Structure

```
Flipkart-agent/
├── doc-agent/          # Backend (FastAPI + OpenAI Agents)
│   ├── api/           # API routes
│   ├── utils/         # Utilities and AI agent logic
│   ├── tools/         # Custom tools for agents
│   ├── main.py        # FastAPI application entry point
│   └── requirements.txt
└── frontend/          # Frontend (React)
    ├── public/
    ├── src/
    │   ├── components/
    │   ├── services/
    │   └── App.js
    └── package.json
```

## Prerequisites

- Python 3.8 or higher
- Node.js 14 or higher
- npm or yarn

## Quick Start

### 1. Backend Setup (FastAPI)

Navigate to the backend directory:

```bash
cd doc-agent
```

Create a virtual environment:

```bash
python -m venv myenv
source myenv/bin/activate  # On Windows: myenv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file in the `doc-agent` directory with your API keys:

```env
OPENAI_API_KEY=your_openai_api_key_here
GOOGLE_API_KEY=your_google_api_key_here  # If using Google services
```

Start the backend server:

```bash
python main.py
```

The backend will be available at `http://localhost:8001`

**Note:** The API endpoint is accessible at `http://localhost:8001/api/query`

### 2. Frontend Setup (React)

Open a new terminal and navigate to the frontend directory:

```bash
cd frontend
```

Install dependencies:

```bash
npm install
```

Create a `.env` file in the `frontend` directory:

```bash
cp .env.example .env
```

Update the `.env` file with the backend URL:

```env
REACT_APP_API_URL=http://localhost:8001/api
```

Start the development server:

```bash
npm start
```

The frontend will be available at `http://localhost:3000`

## Running the Full Application

To run both backend and frontend simultaneously, you'll need two terminal windows:

**Terminal 1 - Backend:**
```bash
cd doc-agent
source myenv/bin/activate  # On Windows: myenv\Scripts\activate
python main.py
```

**Terminal 2 - Frontend:**
```bash
cd frontend
npm start
```

Once both servers are running:
1. Open your browser to `http://localhost:3000`
2. Start chatting with the document agent
3. The frontend will communicate with the backend at `http://localhost:8001/api`

## Features

### Backend
- FastAPI-based REST API
- OpenAI Agents integration for intelligent document querying
- Google authentication support
- Modular architecture with separate routes, utils, and tools

### Frontend
- Modern React chat interface
- Real-time message display
- Loading indicators and error handling
- Responsive design with gradient theme
- Auto-scroll to latest messages

## API Documentation

Once the backend is running, visit:
- Swagger UI: `http://localhost:8001/docs`
- ReDoc: `http://localhost:8001/redoc`

### Main Endpoint

**POST** `/api/query`

Request body:
```json
{
  "query": "Your question here",
  "current_timestamp": "2025-11-02T12:00:00Z",
  "email": "user@example.com"
}
```

Response:
```json
{
  "message": "Agent response here",
  "status": "success",
  "status_code": 200
}
```

## Development

### Backend Development

The backend uses:
- **FastAPI** - Modern web framework for building APIs
- **Uvicorn** - ASGI server
- **Pydantic** - Data validation
- **OpenAI Agents** - AI agent framework
- **Python-dotenv** - Environment variable management

Key files:
- [main.py](doc-agent/main.py) - Application entry point
- [api/routes.py](doc-agent/api/routes.py) - API route definitions
- [utils/ai/agent.py](doc-agent/utils/ai/agent.py) - AI agent implementation

### Frontend Development

The frontend uses:
- **React 18** - UI library
- **Axios** - HTTP client
- **CSS3** - Styling with gradients and animations

Key files:
- [src/App.js](frontend/src/App.js) - Main application component
- [src/components/ChatMessage.js](frontend/src/components/ChatMessage.js) - Message display component
- [src/services/api.js](frontend/src/services/api.js) - Backend API integration

## Production Build

### Backend

For production deployment, consider using:
- Docker for containerization
- Gunicorn with Uvicorn workers
- Environment-specific configuration

### Frontend

Build the production-ready frontend:

```bash
cd frontend
npm run build
```

The optimized build will be in the `frontend/build/` directory.

## Troubleshooting

### Backend Issues

1. **Port already in use**: Change the port in `main.py:10`
2. **Import errors**: Ensure virtual environment is activated and dependencies are installed
3. **API key errors**: Check your `.env` file has the correct API keys

### Frontend Issues

1. **CORS errors**: Ensure backend is running and URL is correct in `.env`
2. **Connection refused**: Check that `REACT_APP_API_URL` matches your backend URL
3. **Module not found**: Run `npm install` to install all dependencies

### Common Issues

- **Backend returns 404**: Make sure you're using the `/api/query` endpoint, not just `/query`
- **Frontend can't connect**: Verify the backend is running on port 8001
- **Environment variables not loading**: Restart the development server after changing `.env`

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test both frontend and backend
5. Submit a pull request

## License

This project is for educational/internal use.
