# NoteCanvas

A flexible notebook/wiki-style application built with Django REST Framework and React TypeScript.

## 🎯 Features

### Core Functionality
- **Multiple Notebooks**: Users can create and manage multiple notebooks (e.g., "Vintage Games", "3D Printer", "Welding Machine Repairs")
- **Topic Pages**: Each notebook contains topic pages with a free-form canvas layout
- **Rich Content**: Add text, hyperlinks, images, videos, and links to other topics
- **Drag & Drop**: Position content items anywhere on the page
- **Web Integration**: Drag and drop content from external websites
- **Privacy Control**: Notebooks can be public or private

### Search & Discovery
- Search within the current page
- Search across all your topics
- Discover public pages from other users
- Tag-based organization for improved searchability

### User Management
- User authentication and authorization
- Role-based permissions (view, edit, create)
- Personal topic index page (like a book's table of contents)

## 🛠️ Tech Stack

### Backend
- **Framework**: Django 4.2+
- **API**: Django REST Framework
- **Authentication**: JWT (Simple JWT)
- **Database**: SQLite (development), PostgreSQL (production)
- **Image Handling**: Pillow

### Frontend
- **Framework**: React 18+
- **Language**: TypeScript
- **Build Tool**: Vite
- **Styling**: TailwindCSS
- **Routing**: React Router
- **HTTP Client**: Axios

## 📁 Project Structure

```
notecanvas/
├── backend/                 # Django REST API
│   ├── backend/            # Django settings
│   ├── notebooks/          # Main app
│   │   ├── models.py      # Data models
│   │   ├── views.py       # API views
│   │   ├── serializers.py # DRF serializers
│   │   └── urls.py        # URL routing
│   ├── manage.py
│   └── requirements.txt
├── frontend/               # React TypeScript
│   ├── src/
│   │   ├── components/    # Reusable components
│   │   ├── pages/         # Page components
│   │   ├── services/      # API services
│   │   ├── types/         # TypeScript types
│   │   └── App.tsx
│   ├── package.json
│   └── vite.config.ts
└── README.md
```

## 🚀 Quick Start

### Prerequisites
- Python 3.10+
- Node.js 18+
- npm or yarn

### Backend Setup

```bash
# Navigate to backend directory
cd backend

# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run migrations
python manage.py migrate

# Create superuser
python manage.py createsuperuser

# Run development server
python manage.py runserver
```

Backend will be available at: `http://localhost:8000`

### Frontend Setup

```bash
# Navigate to frontend directory
cd frontend

# Install dependencies
npm install

# Run development server
npm run dev
```

Frontend will be available at: `http://localhost:5173`

## 📝 Data Models

### Notebook
- User (owner)
- Title
- Description
- Is Public
- Created/Updated timestamps

### Topic
- Notebook (parent)
- Title
- Canvas data (JSON)
- Tags
- Created/Updated timestamps

### ContentItem
- Topic (parent)
- Type (text, image, video, link, topic-link)
- Content/URL
- Position (x, y)
- Size (width, height)
- Style data (JSON)
- Created/Updated timestamps

### User Permissions
- User
- Notebook
- Permission level (view, edit, create)

## 🎨 Key Features Implementation

### Canvas-Based Layout
- Free positioning of content items
- Drag-and-drop interface
- Responsive design

### Rich Media Support
- Text formatting
- Image uploads
- Video embeds (YouTube, Vimeo, etc.)
- Hyperlinks
- Internal topic links

### Search Functionality
- Full-text search
- Tag-based filtering
- Scope selection (current page, my topics, public topics)

### Permission System
- Owner has full control
- Share notebooks with specific permissions
- Public/private visibility toggle

## 🔒 Authentication

The application uses JWT (JSON Web Tokens) for authentication:
- Login/Register endpoints
- Token refresh mechanism
- Protected routes
- User profile management

## 🌐 API Endpoints

```
POST   /api/auth/register/          # User registration
POST   /api/auth/login/             # User login
POST   /api/auth/token/refresh/     # Refresh JWT token

GET    /api/notebooks/              # List user's notebooks
POST   /api/notebooks/              # Create notebook
GET    /api/notebooks/{id}/         # Get notebook details
PUT    /api/notebooks/{id}/         # Update notebook
DELETE /api/notebooks/{id}/         # Delete notebook

GET    /api/topics/                 # List topics
POST   /api/topics/                 # Create topic
GET    /api/topics/{id}/            # Get topic details
PUT    /api/topics/{id}/            # Update topic
DELETE /api/topics/{id}/            # Delete topic

GET    /api/content-items/          # List content items
POST   /api/content-items/          # Create content item
PUT    /api/content-items/{id}/     # Update content item
DELETE /api/content-items/{id}/     # Delete content item

GET    /api/search/                 # Search across topics
GET    /api/public-topics/          # Browse public topics
```

## 🧪 Development

### Running Tests

Backend:
```bash
cd backend
python manage.py test
```

Frontend:
```bash
cd frontend
npm test
```

### Code Style

- Backend: Follow PEP 8 guidelines
- Frontend: ESLint + Prettier configuration

## 📦 Deployment

### Backend Deployment
1. Set environment variables
2. Configure PostgreSQL database
3. Run migrations
4. Collect static files
5. Use Gunicorn + Nginx

### Frontend Deployment
1. Build production bundle: `npm run build`
2. Serve from dist/ folder
3. Configure reverse proxy to backend API

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Push to the branch
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License.

## 🙏 Acknowledgments

- Inspired by notion and similar wiki/notebook applications
- Built with modern web technologies for flexibility and performance

---

**Status**: Initial Development Phase
**Last Updated**: November 4, 2025
