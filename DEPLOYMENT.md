# Deployment Guide

This guide covers deploying the AI Study Assistant on free platforms.

## Option 1: Render (Recommended - Free & Easy)

### Steps:

1. **Create Render Account**
   - Go to https://render.com
   - Sign up with GitHub account

2. **Create New Web Service**
   - Click "New +" → "Web Service"
   - Connect your GitHub repository
   - Select `Ankitsingh2820/summeriser`

3. **Configure Deployment**
   - **Name**: ai-study-assistant
   - **Environment**: Python 3
   - **Region**: Choose closest to you
   - **Branch**: main
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `gunicorn app:app`

4. **Environment Variables**
   - Go to Environment tab
   - Add:
     ```
     FLASK_ENV=production
     DEBUG=False
     ```

5. **Deploy**
   - Click "Create Web Service"
   - Wait 2-3 minutes for deployment
   - Get your live URL (e.g., `https://ai-study-assistant-xxx.onrender.com`)

## Option 2: Heroku (Free Tier)

1. **Install Heroku CLI**: https://devcenter.heroku.com/articles/heroku-cli
2. **Login**: `heroku login`
3. **Create App**: `heroku create your-app-name`
4. **Deploy**: 
   ```bash
   git push heroku main
   ```
5. **Open**: `heroku open`

## Option 3: PythonAnywhere (Free)

1. Go to https://pythonanywhere.com
2. Create account
3. Upload repository files
4. Configure web app with Flask
5. Follow their setup wizard

## Option 4: Railway (Free Credits)

1. Go to https://railway.app
2. Connect GitHub account
3. Create project from GitHub
4. Select your repository
5. Configure start command: `gunicorn app:app`
6. Deploy automatically

## Deployment Checklist

- [x] Procfile created
- [x] requirements.txt updated with gunicorn
- [x] app.py configured for production
- [x] .gitignore includes uploads folder
- [x] Environment variables configured
- [x] All code committed to main branch

## Important Notes

⚠️ **File Uploads Limitation**
- Deployed apps have temporary storage
- Uploaded files are cleared when app restarts
- For persistent storage, add a database (MongoDB, PostgreSQL)

⚠️ **Model Downloads**
- First deployment may take longer (downloading NLTK data)
- Subsequent requests will be fast

⚠️ **Free Tier Limits**
- Render: Free tier has 15-minute inactivity timeout
- Heroku: Free tier ended (consider Render instead)
- PythonAnywhere: Limited usage on free tier

## Getting Your Deployment URL

After deployment, your app will be available at a URL like:
```
https://your-app-name.onrender.com
https://your-app-name.herokuapp.com
https://yourusername.pythonanywhere.com
```

Add this to your GitHub README!

## Troubleshooting

### App not loading
- Check logs in deployment dashboard
- Ensure all dependencies in requirements.txt
- Verify Procfile is correct

### NLTK data errors
- Data downloads automatically on first run
- First request may be slow

### File uploads not working
- Check file size limits
- Verify upload folder permissions
- Use temporary storage, not persistent

## Making Updates

After making changes locally:
```bash
git add .
git commit -m "Your changes"
git push origin main
```

The deployment will automatically redeploy!

---

Need help? Check deployment platform documentation or open an issue on GitHub.
