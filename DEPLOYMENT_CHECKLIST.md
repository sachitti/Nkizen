# Deployment Checklist - NKaizen Flask Application

## Date: February 11, 2026
## Status: Ready for Deployment

---

## ✅ Pre-Deployment Preparation Complete

### Files Created/Updated:
- ✅ `requirements.txt` - Updated with gunicorn and Werkzeug
- ✅ `render.yaml` - Render.com deployment configuration
- ✅ `Procfile` - Heroku/Railway deployment configuration
- ✅ `runtime.txt` - Python version specification
- ✅ `.gitignore` - Already configured correctly

---

## 🚀 Deployment Options

### Option 1: Render.com (Recommended - Easiest)

**Steps:**

1. **Push to GitHub** (if not already done)
```bash
cd "Web Application"
git add .
git commit -m "Ready for deployment - Added deployment configs"
git push origin main
```

2. **Deploy on Render.com**
   - Go to https://render.com
   - Sign up with GitHub
   - Click "New +" → "Web Service"
   - Connect your GitHub repository
   - Select branch (main/master)
   - Render will auto-detect `render.yaml`
   - Click "Create Web Service"
   - Wait 2-3 minutes for deployment

3. **Your App URL**
```
https://nkaizen-app.onrender.com
```

---

### Option 2: Railway.app (Also Easy)

**Steps:**

1. **Push to GitHub** (if not already done)
```bash
cd "Web Application"
git add .
git commit -m "Ready for deployment"
git push origin main
```

2. **Deploy on Railway**
   - Go to https://railway.app
   - Sign up with GitHub
   - Click "New Project" → "Deploy from GitHub repo"
   - Choose your repository
   - Railway auto-detects Python and uses `Procfile`
   - Click "Deploy"

3. **Configure Environment Variables** (in Railway dashboard)
   - `SECRET_KEY` = (generate a random string)
   - `FLASK_ENV` = production

4. **Your App URL**
```
https://nkaizen-app.railway.app
```

---

### Option 3: PythonAnywhere (Beginner-Friendly)

**Steps:**

1. **Sign Up**
   - Go to https://www.pythonanywhere.com
   - Create free account

2. **Upload Code**
   - Use "Files" tab to upload your code
   - Or clone from GitHub in Bash console:
```bash
git clone https://github.com/yourusername/your-repo.git
```

3. **Create Web App**
   - Go to "Web" tab
   - Click "Add a new web app"
   - Choose "Flask"
   - Python version: 3.10

4. **Configure WSGI**
   - Edit WSGI configuration file:
```python
import sys
path = '/home/yourusername/your-repo/Web Application'
if path not in sys.path:
    sys.path.append(path)

from app_modular import app as application
```

5. **Set Static Files Mapping**
   - URL: `/css/`
   - Directory: `/home/yourusername/your-repo/Web Application/css/`
   - URL: `/js/`
   - Directory: `/home/yourusername/your-repo/Web Application/js/`
   - URL: `/images/`
   - Directory: `/home/yourusername/your-repo/Web Application/images/`
   - URL: `/fonts/`
   - Directory: `/home/yourusername/your-repo/Web Application/fonts/`

6. **Reload**
   - Click "Reload" button
   - Access: `https://yourusername.pythonanywhere.com`

---

## 🔍 Post-Deployment Testing

### 1. Basic Functionality Checklist
- [ ] Homepage loads (signup page)
- [ ] Signup form works
- [ ] Login form works
- [ ] Dashboard accessible after login
- [ ] Logout works

### 2. Module Testing
- [ ] Employees module loads (`/emp-details`)
- [ ] Clients module loads (`/client-details`)
- [ ] Inventory module loads (`/inventory`)
- [ ] Reports module loads (`/emp-report`, `/client-report`)
- [ ] Settings module loads (`/settings-branches`)

### 3. Static Files Testing
- [ ] CSS files load correctly (check styling)
- [ ] JavaScript files work (check console for errors)
- [ ] Images display properly
- [ ] Fonts render correctly

### 4. Database Testing
- [ ] Can create new user account
- [ ] Can login with created account
- [ ] Session persists across pages
- [ ] Data operations work (add/edit/delete)

### 5. Security Testing
- [ ] HTTPS is enabled (automatic on most platforms)
- [ ] Session management works
- [ ] Password hashing works
- [ ] Protected routes require login

---

## 🛠️ Troubleshooting Guide

### Issue 1: App Won't Start

**Symptoms:** Deployment fails, app crashes on startup

**Solutions:**
1. Check logs on your platform:
   - Render: Dashboard → Your Service → Logs
   - Railway: Project → Deployments → View Logs
   - PythonAnywhere: Error log in Web tab

2. Verify `requirements.txt` has all dependencies:
```txt
Flask==3.0.0
flask-cors==4.0.0
reportlab==4.4.9
pillow==12.1.0
gunicorn==21.2.0
Werkzeug==3.0.1
```

3. Check start command is correct:
```
gunicorn app_modular:app --bind 0.0.0.0:$PORT
```

---

### Issue 2: Static Files Not Loading

**Symptoms:** No CSS styling, images missing, JavaScript errors

**Solutions:**
1. Check `app_modular.py` has correct static folder configuration:
```python
app = Flask(__name__, static_folder='.', static_url_path='')
```

2. Verify static file routes are working:
```python
@app.route('/css/<path:filename>')
def serve_css(filename):
    return send_from_directory('css', filename)
```

3. Check file paths in templates use correct format:
```html
<link href="/css/style.css" rel="stylesheet">
<script src="/js/script.js"></script>
<img src="/images/logo.png">
```

---

### Issue 3: Database Errors

**Symptoms:** Can't create users, data not persisting

**Solutions:**
1. Ensure database is initialized on first run:
```python
init_db()  # Called in app_modular.py
```

2. Check database file permissions (for PythonAnywhere)

3. For production, consider migrating to PostgreSQL:
   - SQLite data resets on each deployment on some platforms
   - PostgreSQL provides persistent storage

---

### Issue 4: 500 Internal Server Error

**Symptoms:** Pages show "Internal Server Error"

**Solutions:**
1. Check platform logs for detailed error messages

2. Verify all blueprint imports are correct:
```python
from routes.auth import auth_bp
from routes.employees import employees_bp
from routes.clients import clients_bp
from routes.inventory import inventory_bp
from routes.reports import reports_bp
from routes.settings import settings_bp
```

3. Ensure all routes/ files exist and have no syntax errors

4. Check SECRET_KEY is set in environment variables

---

### Issue 5: Routes Not Found (404 Errors)

**Symptoms:** Specific pages return 404

**Solutions:**
1. Verify all blueprints are registered:
```python
app.register_blueprint(auth_bp)
app.register_blueprint(employees_bp)
app.register_blueprint(clients_bp)
app.register_blueprint(inventory_bp)
app.register_blueprint(reports_bp)
app.register_blueprint(settings_bp)
```

2. Check route definitions in blueprint files

3. Verify templates exist in `templates/` folder

---

## 📊 Monitoring After Deployment

### 1. Check Application Logs Regularly
```bash
# Render.com
# Dashboard → Your Service → Logs

# Railway.app
# Project → Deployments → View Logs

# PythonAnywhere
# Web tab → Error log
```

### 2. Monitor Performance
- Response times
- Error rates
- Memory usage
- Database query performance

### 3. Set Up Alerts (Optional)
- Use platform monitoring features
- Set up email alerts for errors
- Monitor uptime

---

## 🔄 Updating Your Deployment

### For Git-Based Deployments (Render, Railway)

```bash
# Make changes locally
cd "Web Application"

# Edit files as needed
# ...

# Commit and push
git add .
git commit -m "Update: description of changes"
git push origin main

# Automatic deployment happens on push
```

### For PythonAnywhere

1. Update files via Files tab or Git pull
2. Click "Reload" button in Web tab
3. Check error log if issues occur

---

## 🎯 Quick Start Commands

### If Using Git (Render/Railway)

```bash
# Navigate to project
cd "Web Application"

# Add all deployment files
git add requirements.txt render.yaml Procfile runtime.txt

# Commit
git commit -m "Add deployment configuration files"

# Push to GitHub
git push origin main

# Then deploy on Render.com or Railway.app
```

### Test Locally Before Deploying

```bash
# Install gunicorn
pip install gunicorn

# Test with gunicorn locally
gunicorn app_modular:app --bind 0.0.0.0:5000

# Visit http://localhost:5000
# Test all functionality

# If everything works, proceed with deployment
```

---

## 📝 Environment Variables to Set

On your deployment platform, set these environment variables:

```
SECRET_KEY = <generate-random-string>
FLASK_ENV = production
```

**Generate SECRET_KEY:**
```python
import os
print(os.urandom(24).hex())
# Copy the output and use as SECRET_KEY
```

---

## 🎉 Success Criteria

Your deployment is successful when:

- ✅ Application loads without errors
- ✅ All pages are accessible
- ✅ Static files (CSS, JS, images) load correctly
- ✅ User registration works
- ✅ User login works
- ✅ All modules function properly
- ✅ Database operations work
- ✅ HTTPS is enabled
- ✅ No console errors in browser

---

## 📞 Support Resources

### Platform Documentation
- **Render.com:** https://render.com/docs
- **Railway.app:** https://docs.railway.app
- **PythonAnywhere:** https://help.pythonanywhere.com

### Flask Documentation
- **Flask:** https://flask.palletsprojects.com
- **Gunicorn:** https://docs.gunicorn.org

### Community Support
- **Stack Overflow:** Tag questions with `flask`, `deployment`
- **Flask Discord:** https://discord.gg/pallets

---

## 🎯 Recommended Next Steps

1. **Deploy to Render.com** (easiest option)
2. **Test all functionality** using checklist above
3. **Share URL** with team/users for testing
4. **Monitor logs** for first 24 hours
5. **Gather feedback** and iterate

---

## 📌 Important Notes

### Database Persistence
- **SQLite** (current): Data may reset on deployment restarts
- **For Production**: Migrate to PostgreSQL for persistent data
- **Quick Fix**: Use platform's persistent disk feature if available

### Free Tier Limitations
- **Render.com**: App sleeps after 15 min inactivity (first load slow)
- **Railway.app**: $5 credit/month (usually enough for testing)
- **PythonAnywhere**: Always-on free tier (limited resources)

### Security Reminders
- ✅ Never commit `.env` files
- ✅ Use strong SECRET_KEY in production
- ✅ Keep `users.db` in `.gitignore`
- ✅ Use HTTPS (automatic on most platforms)
- ✅ Regularly update dependencies

---

**Status:** ✅ Ready for Deployment  
**Recommended Platform:** Render.com  
**Estimated Deployment Time:** 5-10 minutes  
**Created:** February 11, 2026

---

## 🚀 Deploy Now!

Choose your platform and follow the steps above. Good luck! 🎉
