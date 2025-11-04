# GitHub Repository Setup

## Create GitHub Repository

1. Go to [GitHub](https://github.com/new)
2. Fill in the details:
   - **Repository name**: `NotesApp`
   - **Description**: `A flexible notebook/wiki application with canvas-based content positioning`
   - **Visibility**: Public
   - **DON'T** initialize with README, .gitignore, or license (we already have these)
3. Click "Create repository"

## Push to GitHub

After creating the repository on GitHub, run these commands:

```powershell
cd C:\Users\User\Documents\GitHub\NotesApp
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/NotesApp.git
git push -u origin main
```

Replace `YOUR_USERNAME` with your GitHub username.

## Next Steps

### 1. Install Backend Dependencies

```powershell
cd backend
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

### 2. Run Django Migrations

```powershell
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
```

### 3. Start Backend Server

```powershell
python manage.py runserver
```

Backend will run on: http://localhost:8000

### 4. Install Frontend Dependencies

Open a new terminal:

```powershell
cd frontend
npm install
```

### 5. Start Frontend Development Server

```powershell
npm run dev
```

Frontend will run on: http://localhost:5173

## Project is Ready! 🎉

You now have:
- ✅ Complete project structure
- ✅ Django backend with data models
- ✅ React TypeScript frontend with Vite
- ✅ Git repository initialized
- ✅ Ready to push to GitHub
- ✅ Comprehensive documentation

## What's Next?

1. **Configure Django Settings**: Update `backend/backend/settings.py` for CORS, REST Framework, and JWT
2. **Create Serializers**: Add DRF serializers in `backend/notebooks/serializers.py`
3. **Create API Views**: Add viewsets in `backend/notebooks/views.py`
4. **Create Frontend Components**: Build React components for notebooks, topics, and canvas
5. **Add Authentication**: Implement JWT authentication flow
6. **Build Canvas UI**: Create drag-and-drop canvas for content items

## Database Models Created

- **Notebook**: Container for topics (public/private)
- **Topic**: Individual pages with canvas layout
- **ContentItem**: Items on canvas (text, images, videos, links)
- **Tag**: Tags for organizing topics
- **TopicTag**: Many-to-many relationship for tags
- **NotebookPermission**: User permissions (view, edit, admin)
- **MediaFile**: Uploaded media storage

All models are ready in `backend/notebooks/models.py`!
