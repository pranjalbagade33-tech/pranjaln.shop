# Pranjal's Cloud & DevOps Portfolio

A modern, full-stack portfolio built with **React**, **Tailwind CSS**, **Framer Motion**, **Django REST Framework**, and **PostgreSQL/SQLite**.

## Tech Stack

**Frontend:**
- React 18 with Vite
- Tailwind CSS for styling
- Framer Motion for animations
- React Router DOM for routing
- Axios for API requests

**Backend:**
- Django 4.2
- Django REST Framework
- django-cors-headers for cross-origin requests
- SQLite for development / PostgreSQL for production

## Project Structure

```
portfilo/
├── client/                  # React frontend
│   ├── src/
│   │   ├── components/      # Reusable UI components
│   │   ├── pages/           # Page components
│   │   ├── services/        # API client
│   │   └── styles/          # Global CSS
│   └── package.json
│
├── server/                  # Django backend
│   ├── api/                 # REST API app
│   │   ├── models.py        # Data models
│   │   ├── views.py         # API views
│   │   ├── serializers.py   # DRF serializers
│   │   └── urls.py          # API routes
│   ├── portfolio/           # Django settings
│   ├── manage.py
│   └── requirements.txt
│
└── README.md
```

## Setup & Installation

### 1. Clone or Extract the Portfolio

```bash
cd portfilo
```

### 2. Backend Setup

**Activate Virtual Environment:**

```bash
.venv\Scripts\Activate.ps1    # Windows PowerShell
# or
.venv\Scripts\activate        # Windows CMD
# or
source .venv/bin/activate     # macOS/Linux
```

**Install Dependencies:**

```bash
cd server
pip install -r requirements.txt
```

**Run Migrations:**

```bash
python manage.py migrate
```

**Collect Static Files (for production):**

```bash
python manage.py collectstatic --noinput
```

### 3. Frontend Setup

**Install Node Dependencies:**

```bash
cd client
npm install
```

## Running the Application

### Development Mode

**Terminal 1 - Django Backend (port 8000):**

```bash
cd server
python manage.py runserver
```

**Terminal 2 - React Frontend (port 5173):**

```bash
cd client
npm run dev
```

The React app will proxy API requests to Django automatically via Vite's proxy configuration.

**Access the App:**
- Frontend: http://localhost:5173
- API: http://localhost:8000/api/

### Production Mode

**Build React Frontend:**

```bash
cd client
npm run build
```

This creates a `dist/` folder with optimized static assets.

**Run Django with Built Assets:**

```bash
cd server
python manage.py runserver
```

Configure Django to serve the React build by pointing to the `dist` folder in `settings.py` and updating URLs.

## API Endpoints

### Projects
- `GET /api/projects/` - List all projects
- `GET /api/projects/<slug>/` - Get project details

### Skills
- `GET /api/skills/` - List all skills

### Certifications
- `GET /api/certifications/` - List all certifications

### Contact
- `POST /api/contact/` - Submit contact form

## Configuration

### Environment Variables

Create a `.env` file in the `server/` directory:

```
DJANGO_SECRET_KEY=your-secret-key
DJANGO_DEBUG=True
DJANGO_ALLOWED_HOSTS=127.0.0.1,localhost
USE_SQLITE=True
```

For production with PostgreSQL:

```
USE_SQLITE=False
POSTGRES_DB=portfolio_db
POSTGRES_USER=postgres
POSTGRES_PASSWORD=your-password
POSTGRES_HOST=localhost
POSTGRES_PORT=5432
```

### Vite Configuration

The frontend is configured to proxy API requests in `client/vite.config.js`:

```javascript
proxy: {
  '/api': {
    target: 'http://127.0.0.1:8000',
    changeOrigin: true,
  }
}
```

## Features

✨ **Modern UI/UX**
- Glassmorphism design with backdrop blur
- Smooth animations and transitions
- Responsive grid layouts
- Dark theme optimized for readability

🎯 **Interactive Components**
- Animated hero section
- Project filtering by category
- Skill cards with hover effects
- Contact form with validation
- Staggered animations on load

🔗 **Full API Integration**
- Projects, skills, certifications endpoints
- Contact form submission
- CORS-enabled for cross-origin requests

📱 **Responsive Design**
- Mobile-first approach
- Tailwind CSS utilities
- Flexible grid and flexbox layouts

## Customization

### Add New Projects

Use Django admin or the API to add projects:

```bash
python manage.py createsuperuser
# Visit http://localhost:8000/admin/
```

### Update Portfolio Content

1. **Projects**: Edit via Django admin panel
2. **Skills**: Add through Django ORM or fixtures
3. **Certifications**: Manage in Django admin
4. **Contact Info**: Update in Contact page component

### Styling

Tailwind CSS classes are used throughout. Customize the theme in `client/tailwind.config.js`.

## Deployment

### Docker Deployment (Optional)

Create a `Dockerfile` in the root:

```dockerfile
FROM node:20 AS frontend
WORKDIR /app/client
COPY client/package*.json ./
RUN npm install && npm run build

FROM python:3.11
WORKDIR /app
COPY server/requirements.txt ./
RUN pip install -r requirements.txt
COPY server/ ./
COPY --from=frontend /app/client/dist ./static/
CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]
```

Build and run:

```bash
docker build -t portfolio .
docker run -p 8000:8000 portfolio
```

### Heroku / Railway / Render

1. Build React frontend
2. Copy `dist` to Django static folder
3. Deploy Django app
4. Set environment variables in platform settings

## Troubleshooting

**CORS Errors:**
- Ensure `corsheaders.middleware.CorsMiddleware` is in Django MIDDLEWARE
- Check `CORS_ALLOWED_ORIGINS` in settings.py

**API Not Responding:**
- Verify Django server is running on port 8000
- Check browser console for network errors
- Confirm API endpoint URLs in `services/api.js`

**Database Errors:**
- Run `python manage.py migrate`
- Delete `db.sqlite3` and re-run migrations if corrupted

**Node/npm Issues:**
- Clear cache: `npm cache clean --force`
- Reinstall: `rm -rf node_modules && npm install`

## Performance Tips

- Use `django-debug-toolbar` for profiling
- Enable CSS minification in Tailwind build
- Consider CDN for static assets in production
- Use database indexing for large datasets
- Implement pagination for API endpoints

## Security

- **CSRF Protection**: Django's built-in CSRF middleware
- **CORS**: Configured to allow specific origins
- **Environment Variables**: Keep secrets in `.env`
- **Dependencies**: Regularly update packages
- **SQL Injection**: DRF/ORM handles parameterized queries

## License

© 2026 Pranjal Bagade. All rights reserved.

## Support

For issues or questions, reach out via the contact form or visit the portfolio website.

---

Built with ❤️ using modern web technologies.
