# Public Deployment Guide - Flask Application

## Date: February 11, 2026
## Purpose: Deploy Flask application publicly for testing

---

## Quick Deployment Options

### Option 1: Render.com (Recommended - FREE) ⭐

**Pros:**
- ✅ Free tier available
- ✅ Easy deployment from GitHub
- ✅ Automatic HTTPS
- ✅ No credit card required
- ✅ Good for testing

**Steps:**

1. **Prepare Your Repository**
```bash
# Ensure these files exist in your repo
- app_modular.py
- requirements.txt
- routes/
- templates/
- static/ (css, js, images, fonts)
```

2. **Create `requirements.txt`** (if not exists)
```txt
Flask==2.3.0
Flask-CORS==4.0.0
Werkzeug==2.3.0
gunicorn==21.2.0
```

3. **Create `render.yaml`** (for easy deployment)
```yaml
services:
  - type: web
    name: nkaizen-app
    env: python
    buildCommand: pip install -r requirements.txt
    startCommand: gunicorn app_modular:app
    envVars:
      - key: PYTHON_VERSION
        value: 3.11.0
      - key: SECRET_KEY
        generateValue: true
```

4. **Deploy on Render**
- Go to https://render.com
- Sign up with GitHub
- Click "New +" → "Web Service"
- Connect your GitHub repository
- Select branch (main/master)
- Render will auto-detect Python
- Click "Create Web Service"
- Wait 2-3 minutes for deployment

5. **Access Your App**
```
https://nkaizen-app.onrender.com
```

---

### Option 2: Railway.app (Easy - FREE) ⭐

**Pros:**
- ✅ $5 free credit monthly
- ✅ Very easy deployment
- ✅ GitHub integration
- ✅ Automatic deployments

**Steps:**

1. **Go to Railway.app**
- Visit https://railway.app
- Sign up with GitHub

2. **Create New Project**
- Click "New Project"
- Select "Deploy from GitHub repo"
- Choose your repository

3. **Configure**
- Railway auto-detects Python
- Set start command: `gunicorn app_modular:app`
- Add environment variable: `SECRET_KEY=your-secret-key`

4. **Deploy**
- Click "Deploy"
- Get public URL: `https://your-app.railway.app`

---

### Option 3: PythonAnywhere (Simple - FREE)

**Pros:**
- ✅ Free tier (always free)
- ✅ Easy for beginners
- ✅ Web-based console
- ✅ Good for small apps

**Steps:**

1. **Sign Up**
- Go to https://www.pythonanywhere.com
- Create free account

2. **Upload Code**
- Use "Files" tab to upload your code
- Or clone from GitHub:
```bash
git clone https://github.com/yourusername/your-repo.git
```

3. **Create Web App**
- Go to "Web" tab
- Click "Add a new web app"
- Choose "Flask"
- Python version: 3.10

4. **Configure WSGI**
Edit `/var/www/yourusername_pythonanywhere_com_wsgi.py`:
```python
import sys
path = '/home/yourusername/your-repo/Web Application'
if path not in sys.path:
    sys.path.append(path)

from app_modular import app as application
```

5. **Set Static Files**
- URL: `/static/`
- Directory: `/home/yourusername/your-repo/Web Application/`

6. **Reload**
- Click "Reload" button
- Access: `https://yourusername.pythonanywhere.com`

---

### Option 4: Heroku (Popular - FREE tier ending)

**Note:** Heroku ended free tier, but still good for production

**Steps:**

1. **Install Heroku CLI**
```bash
# Windows
winget install Heroku.HerokuCLI

# Or download from https://devcenter.heroku.com/articles/heroku-cli
```

2. **Create `Procfile`**
```
web: gunicorn app_modular:app
```

3. **Create `runtime.txt`**
```
python-3.11.0
```

4. **Deploy**
```bash
heroku login
heroku create nkaizen-app
git push heroku main
heroku open
```

---

### Option 5: Vercel (Serverless - FREE)

**Pros:**
- ✅ Free tier
- ✅ Fast deployment
- ✅ GitHub integration
- ✅ Automatic HTTPS

**Steps:**

1. **Create `vercel.json`**
```json
{
  "version": 2,
  "builds": [
    {
      "src": "app_modular.py",
      "use": "@vercel/python"
    }
  ],
  "routes": [
    {
      "src": "/(.*)",
      "dest": "app_modular.py"
    }
  ]
}
```

2. **Deploy**
```bash
# Install Vercel CLI
npm i -g vercel

# Deploy
vercel
```

---

## Pre-Deployment Checklist

### 1. Security ✅

**Update `app_modular.py`:**
```python
# Change this:
app.secret_key = os.environ.get('SECRET_KEY', 'nkaizen-consulting-secret-key-2024')

# To this (more secure):
app.secret_key = os.environ.get('SECRET_KEY', os.urandom(24).hex())

# Set debug to False for production
app.run(debug=False, host='0.0.0.0', port=5000)
```

**Create `.env` file (don't commit!):**
```bash
SECRET_KEY=your-super-secret-key-here
FLASK_ENV=production
DATABASE=users.db
```

**Update `.gitignore`:**
```
# Environment
.env
*.env

# Database
*.db
users.db

# Python
__pycache__/
*.pyc
*.pyo
*.pyd
.Python
env/
venv/

# IDE
.vscode/
.idea/
*.swp
*.swo

# OS
.DS_Store
Thumbs.db
```

### 2. Database ✅

**For SQLite (current):**
- SQLite works but data resets on each deployment
- Good for testing only

**For Production (recommended):**
- Use PostgreSQL or MySQL
- Update database connection in blueprints

**PostgreSQL Example:**
```python
import psycopg2
import os

def get_db():
    conn = psycopg2.connect(os.environ.get('DATABASE_URL'))
    return conn
```

### 3. Static Files ✅

Ensure all paths are correct:
```python
# In app_modular.py
app = Flask(__name__, 
            static_folder='.',  # Current directory
            static_url_path='')  # Root URL
```

### 4. Requirements ✅

**Create/Update `requirements.txt`:**
```bash
cd "Web Application"
pip freeze > requirements.txt
```

Or manually create:
```txt
Flask==2.3.0
Flask-CORS==4.0.0
Werkzeug==2.3.0
gunicorn==21.2.0
python-dotenv==1.0.0
```

### 5. Environment Variables ✅

Set these on your hosting platform:
```
SECRET_KEY=your-secret-key
FLASK_ENV=production
DATABASE_URL=your-database-url (if using PostgreSQL)
```

---

## Testing Your Deployment

### 1. Basic Functionality
- [ ] Homepage loads
- [ ] Signup works
- [ ] Login works
- [ ] Dashboard accessible
- [ ] All modules load

### 2. Static Files
- [ ] CSS loads correctly
- [ ] JavaScript works
- [ ] Images display
- [ ] Fonts render

### 3. Database Operations
- [ ] User registration
- [ ] User login
- [ ] Data persistence
- [ ] CRUD operations

### 4. Security
- [ ] HTTPS enabled
- [ ] Session management works
- [ ] Password hashing works
- [ ] No sensitive data exposed

---

## Recommended Deployment (Step-by-Step)

### Using Render.com (Easiest)

**Step 1: Prepare Repository**
```bash
cd "Web Application"

# Create requirements.txt
echo "Flask==2.3.0
Flask-CORS==4.0.0
Werkzeug==2.3.0
gunicorn==21.2.0" > requirements.txt

# Create render.yaml
echo "services:
  - type: web
    name: nkaizen-app
    env: python
    buildCommand: pip install -r requirements.txt
    startCommand: gunicorn app_modular:app --bind 0.0.0.0:$PORT
    envVars:
      - key: PYTHON_VERSION
        value: 3.11.0
      - key: SECRET_KEY
        generateValue: true" > render.yaml

# Commit and push
git add .
git commit -m "Add deployment configuration"
git push origin main
```

**Step 2: Deploy on Render**
1. Go to https://render.com
2. Sign up with GitHub
3. Click "New +" → "Web Service"
4. Connect your repository
5. Render auto-detects configuration
6. Click "Create Web Service"
7. Wait 2-3 minutes

**Step 3: Get Your URL**
```
https://nkaizen-app.onrender.com
```

**Step 4: Test**
- Visit the URL
- Test signup/login
- Test all modules

---

## Sharing with Others

### Share Your Public URL

**Render.com:**
```
https://nkaizen-app.onrender.com
```

**Railway.app:**
```
https://nkaizen-app.railway.app
```

**PythonAnywhere:**
```
https://yourusername.pythonanywhere.com
```

### Create Test Accounts

For testers, provide:
```
Test Account 1:
- User ID: test1
- Password: Test@123

Test Account 2:
- User ID: test2
- Password: Test@456
```

### Share Documentation

Share these links:
- GitHub Repository: `https://github.com/yourusername/your-repo`
- Live Demo: `https://your-app.onrender.com`
- Documentation: Link to README.md

---

## Monitoring & Maintenance

### 1. Check Logs
```bash
# Render.com
# Go to Dashboard → Your Service → Logs

# Railway.app
# Go to Project → Deployments → View Logs

# Heroku
heroku logs --tail
```

### 2. Monitor Performance
- Response times
- Error rates
- Database queries
- Memory usage

### 3. Update Application
```bash
# Make changes locally
git add .
git commit -m "Update: description"
git push origin main

# Auto-deploys on most platforms
```

---

## Troubleshooting

### Issue 1: App Not Starting
**Check:**
- `requirements.txt` has all dependencies
- `gunicorn` is installed
- Start command is correct: `gunicorn app_modular:app`

### Issue 2: Static Files Not Loading
**Fix:**
```python
# In app_modular.py
app = Flask(__name__, 
            static_folder='.',
            static_url_path='')

# Or use absolute paths in templates
<link href="{{ url_for('static', filename='css/style.css') }}">
```

### Issue 3: Database Errors
**Fix:**
- Ensure `users.db` is created on first run
- Check `init_db()` is called
- For production, use PostgreSQL

### Issue 4: 500 Internal Server Error
**Check logs:**
```bash
# Enable debug temporarily
app.run(debug=True)

# Check platform logs
# Render: Dashboard → Logs
# Railway: Project → Logs
```

---

## Cost Comparison

| Platform | Free Tier | Limits | Best For |
|----------|-----------|--------|----------|
| **Render.com** | ✅ Yes | 750 hrs/month | Testing, demos |
| **Railway.app** | ✅ $5 credit | $5/month free | Small apps |
| **PythonAnywhere** | ✅ Yes | Always free | Learning, testing |
| **Heroku** | ❌ No | $7/month | Production |
| **Vercel** | ✅ Yes | Serverless limits | Serverless apps |

**Recommendation:** Start with **Render.com** for easy deployment and testing.

---

## Production Considerations

### For Real Production Use:

1. **Use Production Database**
   - PostgreSQL (recommended)
   - MySQL
   - Not SQLite

2. **Add Security**
   - HTTPS (automatic on most platforms)
   - CSRF protection
   - Rate limiting
   - Input validation

3. **Add Monitoring**
   - Error tracking (Sentry)
   - Performance monitoring
   - Uptime monitoring

4. **Add Backups**
   - Database backups
   - Code backups
   - Regular snapshots

5. **Use CDN**
   - For static files
   - Faster loading
   - Reduced server load

---

## Quick Start Command

```bash
# 1. Ensure you're in the right directory
cd "Web Application"

# 2. Create requirements.txt
echo "Flask==2.3.0
Flask-CORS==4.0.0
Werkzeug==2.3.0
gunicorn==21.2.0" > requirements.txt

# 3. Test locally with gunicorn
pip install gunicorn
gunicorn app_modular:app

# 4. Push to GitHub
git add .
git commit -m "Ready for deployment"
git push origin main

# 5. Deploy on Render.com (follow steps above)
```

---

## Summary

**Easiest Option:** Render.com
- Free tier
- GitHub integration
- Automatic deployments
- Public URL in 3 minutes

**Your App Will Be Available At:**
```
https://nkaizen-app.onrender.com
```

**Share With Others:**
- Send them the URL
- Provide test credentials
- Share GitHub repo for code review

---

**Created:** February 11, 2026  
**Status:** Ready for deployment  
**Recommended:** Render.com for quick public testing
