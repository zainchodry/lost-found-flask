
# Lost & Found Web App

This is a Flask-based web application for posting and searching lost and found items. Users can register, login, post lost/found items, upload images, and find potential matches for their items.

## Features

- User registration and login (with password hashing)
- Post lost and found items
- Upload images for items
- Search for potential matches based on city and keywords
- Flask-Login integration for user sessions

## Installation

1. Clone the repository
```bash
git clone <repository_url>
cd lost_found_app
```
2. Create a virtual environment
```bash
python -m venv venv
source venv/bin/activate   # Linux/Mac
venv\Scripts\activate    # Windows
```
3. Install dependencies
```bash
pip install -r requirements.txt
```
4. Run the application
```bash
export FLASK_APP=run.py      # Linux/Mac
set FLASK_APP=run.py         # Windows
flask run
```
The app will be available at `http://127.0.0.1:5000/`

## File Structure

```
lost_found_app/
│
├── app/
│   ├── __init__.py
│   ├── forms.py
│   ├── routes.py
│   ├── models.py
│   ├── utils.py
│   ├── templates/
│   │   ├── base.html
│   │   ├── home.html
│   │   ├── register.html
│   │   ├── login.html
│   │   ├── post_lost.html
│   │   └── post_found.html
│   └── static/
│       └── uploads/
├── config.py
├── run.py
├── requirements.txt
└── README.md
```

## Notes

- Ensure the `UPLOAD_FOLDER` path exists (it will automatically be created on app startup).
- Modify `config.py` for database configuration (currently using SQLite).
- Only images (jpg, png, jpeg) are allowed for uploads.