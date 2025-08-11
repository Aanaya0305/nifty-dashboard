
NiftyDesk - Heroku deploy-ready preview package
----------------------------------------------

Files included:
- app.py                # Flask backend serving / and /api/data
- templates/index.html  # Frontend (mobile-friendly)
- static/styles.css     # Styles for frontend
- static/oi_buildup.png # Example chart (optional)
- sample_oi.json        # Sample data (returned by /api/data)
- Procfile              # Heroku process file
- requirements.txt      # Python dependencies

Quick mobile-friendly deploy steps (Heroku):
1. Create a free account on https://heroku.com and login via mobile browser.
2. Create a new GitHub repository and upload these files (use "Upload files" in GitHub web).
3. On Heroku dashboard (mobile):
   - Create new app -> Give a name -> Choose region.
   - In Deploy tab, connect to GitHub -> authorize -> select repo -> Connect.
   - In Deploy section, click 'Deploy Branch' (main) to start build.
4. In Settings -> Config Vars: add any environment variables if needed (none required for preview).
5. After deploy completes, open the app URL from Heroku -> you will see the preview dashboard.
6. To map domain (optional): In Heroku dashboard -> Settings -> Domains -> Add domain -> Follow instructions on GoDaddy to add CNAME/A records.
7. For live data: modify app.py to fetch real API and update sample_oi.json generation logic.

If you get stuck at any step, paste the error or screen here and I'll guide you step-by-step.
