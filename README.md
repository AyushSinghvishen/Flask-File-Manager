# Flask File Manager

A simple and secure Flask-based file manager that allows users to register, authenticate, upload, and manage files. Files are stored on the server, while metadata is saved in a SQLite database. Users can list and download their files, making this a practical project to demonstrate web app development with Flask.

---

## Features

- **User Registration**: Create new accounts with unique usernames.  
- **Authentication**: Secure routes with HTTP Basic Auth.  
- **File Upload**: Upload files directly to the server.  
- **File Metadata**: Store filenames and ownership in SQLite.  
- **List Files**: View all files uploaded by the logged-in user.  
- **Download Files**: Securely download files you own.  
- **Simple & Clean Code**: Easy to understand and extend.

---

## API Endpoints

| Endpoint           | Method | Description                          |
|-------------------|--------|--------------------------------------|
| `/register`        | POST   | Register a new user                   |
| `/upload`          | POST   | Upload a file (auth required)         |
| `/files`           | GET    | List all files of logged-in user      |
| `/download/<id>`   | GET    | Download a file by its ID (auth required) |

---

## Notes

- Uploaded files are saved in the `uploads/` folder.  
- Database (`file_manager.db`) contains file metadata and user info.  
- Authentication ensures users can only access their own files.  
- `.gitignore` excludes `uploads/` and `file_manager.db` from GitHub.

---

## Technologies Used

- Python 3.x  
- Flask  
- Flask-SQLAlchemy  
- Flask-HTTPAuth  
- Werkzeug (for password hashing)  
- SQLite
