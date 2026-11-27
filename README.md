# CodeAlpha URL Shortener

A URL shortener built with Python, Flask, SQLite, HTML, and CSS.

## Features
- Shorten valid HTTP/HTTPS URLs
- Redirect short links to original destinations
- Save links in SQLite
- View URL history
- Copy short links
- Delete saved links
- Basic URL validation and not-found page

## Project structure
```text
CodeAlpha_URL_Shortener/
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
├── static/
│   └── style.css
└── templates/
    ├── index.html
    ├── history.html
    └── not_found.html
```
The `urls.db` database is created automatically when the application runs.

## Run on Windows
1. Open this folder in VS Code.
2. Open Terminal → New Terminal.
3. Create a virtual environment:
   ```powershell
   py -m venv venv
   ```
4. Install Flask:
   ```powershell
   .\venv\Scripts\python.exe -m pip install -r requirements.txt
   ```
5. Run the app:
   ```powershell
   .\venv\Scripts\python.exe app.py
   ```
6. Open `http://127.0.0.1:5000/` in Chrome.

Keep the terminal open while using the site. Press Ctrl+C to stop it.

This Flask development server is for local learning/testing, not public production deployment.
