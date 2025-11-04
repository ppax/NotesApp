# NoteCanvas Project - Copilot Instructions

## Project Overview
NoteCanvas is a flexible notebook/wiki-style application built with Django REST Framework (backend) and React TypeScript with Vite (frontend).

## Tech Stack
- **Backend**: Django 4.2+, Django REST Framework, SQLite (development)
- **Frontend**: React 18+, TypeScript, Vite, TailwindCSS
- **Authentication**: JWT tokens
- **Media**: Rich media support (images, videos, files)

## Key Features
1. **Notebooks**: Users can create multiple notebooks (public/private)
2. **Topics**: Each notebook contains topic pages with canvas-based layout
3. **Content Items**: Text, hyperlinks, images, videos, links to other topics - positioned anywhere on page
4. **Drag & Drop**: Move content items freely, drag from external web pages
5. **Search**: Search within current page, all user topics, or public pages
6. **Tags**: Tagging system for topics to improve searchability
7. **Permissions**: User roles (view, edit, create)
8. **Index Page**: Main page shows list of user's topics like a book index

## Project Structure
```
notecanvas/
├── backend/           # Django REST API
│   ├── manage.py
│   ├── backend/       # Django settings
│   ├── notebooks/     # Main app (models, views, serializers)
│   └── requirements.txt
├── frontend/          # React TypeScript
│   ├── src/
│   ├── package.json
│   └── vite.config.ts
└── README.md
```

## Development Guidelines
- Follow Django REST Framework best practices
- Use TypeScript strict mode
- Implement responsive design with TailwindCSS
- Use React hooks and functional components
- Maintain consistent code style with AuctionApp project
- API endpoints follow RESTful conventions
- Use JWT for authentication

## Status: Setting up project structure
