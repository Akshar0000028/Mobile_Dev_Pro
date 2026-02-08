# MobileDevPro

> **AI-powered mobile development assistant built with LangGraph, LangChain, and Google Gemini**

MobileDevPro is a production-ready full-stack AI agent specialized in mobile development. It helps developers with code generation, bug detection, code review, and provides expert guidance for iOS (Swift), Android (Kotlin), React Native, and Flutter development.

---

## 🚀 Features

- **Multi-Platform Support**: iOS, Android, React Native, Flutter
- **Code Generation**: Production-ready code with best practices
- **Bug Detection**: AI-powered code analysis and issue identification
- **Code Review**: Optimization suggestions and refactoring tips
- **Conversation History**: Persistent chat sessions
- **Semantic Code Search**: Vector DB-powered code search (FAISS)
- **Modern UI**: Glassmorphism design with smooth animations
- **Real-time Chat**: Interactive chat interface with streaming support

---

## 🛠️ Tech Stack

### Backend (Python)
- **FastAPI** - High-performance web framework
- **LangGraph** - Agent workflow orchestration  
- **LangChain** - Tool calling and LLM integration
- **Google Gemini** - Reasoning engine (gemini-1.5-pro)
- **PostgreSQL** - Primary database
- **Redis** - Caching and session management
- **FAISS** - Vector database for semantic search
- **SQLAlchemy** - ORM
- **JWT** - Authentication

### Frontend (React + TypeScript)
- **React 18** + **TypeScript**
- **Vite** - Build tool
- **Tailwind CSS** - Styling
- **Framer Motion** - Animations
- **Zustand** - State management
- **Axios** - HTTP client
- **React Router** - Navigation
- **React Syntax Highlighter** - Code display

---

## 📁 Project Structure

```
MobileDevPro/
├── backend/                    # Python backend
│   ├── app/
│   │   ├── agents/            # LangGraph agent workflows
│   │   ├── api/               # FastAPI endpoints
│   │   ├── database/          # Database configuration
│   │   ├── models/            # SQLAlchemy models
│   │   ├── schemas/           # Pydantic schemas
│   │   ├── services/          # Business logic
│   │   ├── tools/             # LangChain tools
│   │   ├── config.py          # Configuration
│   │   └── main.py            # FastAPI app
│   ├── requirements.txt
│   └── .env.example
│
└── frontend/                   # React frontend
    ├── src/
    │   ├── api/               # API client
    │   ├── components/        # React components
    │   ├── pages/             # Page components
    │   ├── store/             # Zustand stores
    │   ├── styles/            # CSS files
    │   ├── types/             # TypeScript types
    │   ├── App.tsx            # Main app
    │   └── main.tsx           # Entry point
    ├── package.json
    └── .env
```

---

## ⚙️ Setup Instructions

### Prerequisites
- **Python 3.10+**
- **Node.js 18+**
- **PostgreSQL** (local or Docker)
- **Redis** (local or Docker)
- **Google Gemini API Key** ([Get it here](https://makersuite.google.com/app/apikey))

### 1. Database Setup

#### Option A: Using Docker
```bash
# PostgreSQL
docker run -d --name mobiledevpro-postgres \
  -e POSTGRES_DB=mobiledevpro \
  -e POSTGRES_USER=postgres \
  -e POSTGRES_PASSWORD=password \
  -p 5432:5432 postgres:15

# Redis
docker run -d --name mobiledevpro-redis \
  -p 6379:6379 redis:7
```

#### Option B: Local Installation
Install PostgreSQL and Redis on your system.

### 2. Backend Setup

```bash
cd backend

# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Create .env file
copy .env.example .env

# Edit .env and add your Gemini API key
# GOOGLE_API_KEY=your-gemini-api-key-here

# Initialize database (tables will be created automatically on first run)
# Run the backend
python -m app.main
```

The backend will start on `http://localhost:8000`

### 3. Frontend Setup

```bash
cd frontend

# Install dependencies
npm install

# Start development server
npm run dev
```

The frontend will start on `http://localhost:5173`

---

## 🔑 Environment Variables

### Backend (`.env`)
```env
DATABASE_URL=postgresql://postgres:password@localhost:5432/mobiledevpro
REDIS_URL=redis://localhost:6379/0
SECRET_KEY=your-secret-key-min-32-characters
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
GOOGLE_API_KEY=your-gemini-api-key
FAISS_INDEX_PATH=./faiss_index
CORS_ORIGINS=http://localhost:5173
```

### Frontend (`.env`)
```env
VITE_API_URL=http://localhost:8000
```

---

## 🎯 Usage

1. **Register**: Create an account at `http://localhost:5173/register`
2. **Login**: Sign in with your credentials
3. **Select Platform**: Choose iOS, Android, React Native, or Flutter
4. **Start Chatting**: Ask questions, generate code, debug issues
5. **View History**: Access previous conversations from the sidebar

### Example Prompts

- "Create a SwiftUI login screen with email and password fields"
- "Generate a Jetpack Compose button with gradient background"
- "Review this Flutter code for performance issues"
- "Debug this React Native navigation error"

---

## 🔌 API Endpoints

### Authentication
- `POST /api/auth/register` - Register new user
- `POST /api/auth/login` - Login user
- `GET /api/auth/me` - Get current user

### Chat
- `POST /api/chat/conversations` - Create conversation
- `GET /api/chat/conversations` - Get all conversations
- `GET /api/chat/conversations/{id}` - Get messages
- `POST /api/chat/message` - Send message
- `DELETE /api/chat/conversations/{id}` - Delete conversation

### Code
- `POST /api/code/generate` - Generate code
- `POST /api/code/analyze` - Analyze code for bugs
- `POST /api/code/search` - Semantic code search

---

## 🧪 Testing

### Backend
```bash
cd backend
pytest tests/ -v
```

### Frontend
```bash
cd frontend
npm run test
```

---

## 📦 Building for Production

### Backend
```bash
cd backend
gunicorn app.main:app --workers 4 --worker-class uvicorn.workers.UvicornWorker --bind 0.0.0.0:8000
```

### Frontend
```bash
cd frontend
npm run build
npm run preview
```

---

## 🛡 Security

- JWT-based authentication
- Password hashing with bcrypt
- CORS protection
- SQL injection prevention (SQLAlchemy ORM)
- Input validation (Pydantic)

---

## 🎨 Design Features

- **Glassmorphism** UI elements
- **Gradient** backgrounds and buttons
- **Smooth animations** with Framer Motion
- **Responsive** design (mobile-first)
- **Dark mode** optimized
- **Accessibility** (WCAG 2.1 AA)

---

## 📚 Documentation

- [Implementation Plan](./implementation_plan.md)
- [Task List](./task.md)
- [API Documentation](http://localhost:8000/docs) (Swagger UI)

---

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

---

## 📄 License

MIT License

---

## 🙏 Acknowledgments

- **LangChain** & **LangGraph** for agent orchestration
- **Google Gemini** for AI capabilities
- **FastAPI** for the excellent web framework
- **React** & **Tailwind CSS** for frontend tools

---

## 📧 Support

For issues or questions, please create an issue on GitHub.

---

**Built with ❤️ using Google Gemini, LangGraph, and modern web technologies**
