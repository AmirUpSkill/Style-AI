# 🛍️ Style AI

> **AI-Powered Fashion Search Engine** - Search for clothing and fashion products using natural language prompts, inspired by Google Lens.

![Style AI Demo](https://via.placeholder.com/800x400/6366f1/ffffff?text=Style+AI+Demo)

## 🎯 Overview

Style AI is an intelligent chatbot that allows users to search for clothing and fashion products using natural language queries. Simply type what you're looking for (e.g., "black jacket from Zara") and get a curated list of relevant items with detailed product information.

### ✨ Key Features

- 🔍 **Natural Language Search**: Search using conversational prompts
- 🎨 **Modern UI/UX**: Clean, intuitive interface inspired by Google Search and ChatGPT
- 📱 **Responsive Design**: Works seamlessly on desktop and mobile
- 🌙 **Dark/Light Mode**: Toggle between themes
- 🛒 **Direct Purchase Links**: One-click access to original product pages
- ⚡ **Fast Results**: Powered by FireCrawl API for real-time web scraping

## 🏗️ Architecture

```
Style AI/
├── 🎨 Frontend (React + TypeScript + Vite)
├── ⚙️ Backend (FastAPI + Python)
├── 🔥 FireCrawl API (Search & Scraping)
└── 🐘 Database (Neon PostgreSQL)
```

## 🚀 Quick Start

### Prerequisites

- **Node.js** (v18+ with pnpm)
- **Python** (v3.9+)
- **Docker & Docker Compose**
- **FireCrawl API Key**

### 1. Clone Repository

```bash
git clone https://github.com/yourusername/style-ai.git
cd style-ai
```

### 2. Environment Setup

Create a `.env` file in the `backend/` directory:

```env
# FireCrawl API Configuration
FIRECRAWL_API_KEY=fc-your-api-key-here

# Database Configuration
DATABASE_URL=postgresql://styleai_user:styleai_password@localhost:5432/styleai_db

# Application Configuration
ENVIRONMENT=development
DEBUG=true
```

### 3. Start with Docker

```bash
# Start all services
docker-compose up -d

# Check status
docker-compose ps
```

### 4. Manual Setup (Alternative)

#### Backend Setup
```bash
cd backend
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```

#### Frontend Setup (Coming Soon)
```bash
cd frontend
pnpm install
pnpm dev
```

## 📋 API Documentation

### Search Endpoint

**POST** `/api/v1/search`

```json
{
  "query": "black jacket from Zara"
}
```

**Response:**
```json
{
  "success": true,
  "data": {
    "items": [
      {
        "title": "Black Faux Leather Biker Jacket",
        "url": "https://www.zara.com/us/en/black-jacket-p01234567.html",
        "description": "A classic black biker jacket in faux leather...",
        "imageUrl": "https://static.zara.net/photos/jacket.jpg",
        "source": "zara.com"
      }
    ]
  }
}
```

## 🛠️ Tech Stack

### Frontend
- **React 18** - Modern React with hooks
- **TypeScript** - Type-safe development
- **Vite** - Lightning-fast build tool
- **TailwindCSS** - Utility-first styling
- **ShadCN/UI** - Beautiful component library
- **pnpm** - Fast package manager

### Backend
- **FastAPI** - High-performance Python API framework
- **Pydantic** - Data validation and settings
- **SQLAlchemy** - Database ORM
- **Alembic** - Database migrations
- **pytest** - Testing framework

### Infrastructure
- **Docker** - Containerization
- **PostgreSQL** - Primary database (Neon DB in production)
- **FireCrawl API** - Web search and scraping
- **GitHub Actions** - CI/CD pipeline

## 🎨 UI/UX Design

### Layout Structure
```
┌─────────────────────────────────────┐
│ Style AI    [🌙] Theme Toggle       │ ← Header
├─────────────────────────────────────┤
│                                     │
│        [Search for fashion...]      │ ← Search Bar
│                                     │
│ ┌─────┐ ┌─────┐ ┌─────┐ ┌─────┐    │
│ │Item │ │Item │ │Item │ │Item │    │ ← Results Grid
│ │  1  │ │  2  │ │  3  │ │  4  │    │
│ └─────┘ └─────┘ └─────┘ └─────┘    │
└─────────────────────────────────────┘
```

### Color Scheme
- **Primary**: Indigo (#6366f1)
- **Secondary**: Slate (#64748b)
- **Accent**: Rose (#f43f5e)
- **Background**: White/Dark mode adaptive

## 📈 Roadmap

### Phase 1 - MVP ✅
- [x] Project structure setup
- [x] Backend API foundation
- [ ] Frontend implementation
- [ ] Basic search functionality
- [ ] Docker deployment

### Phase 2 - Enhanced Features
- [ ] User authentication
- [ ] Search history
- [ ] Favorites system
- [ ] Advanced filters
- [ ] Mobile app (React Native)

### Phase 3 - AI Integration
- [ ] Image search capability
- [ ] Style recommendations
- [ ] Price comparison
- [ ] Trend analysis

## 🤝 Contributing

We welcome contributions! Please see our [Contributing Guide](CONTRIBUTING.md) for details.

### Development Workflow
1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- **FireCrawl API** - For providing powerful web scraping capabilities
- **ShadCN/UI** - For the beautiful component library
- **Tailwind Team** - For the amazing CSS framework

---

<div align="center">
  <p>Built with ❤️ by the Style AI Team</p>
  <p>
    <a href="#-overview">Overview</a> •
    <a href="#-quick-start">Quick Start</a> •
    <a href="#-api-documentation">API Docs</a> •
    <a href="#-contributing">Contributing</a>
  </p>
</div>
