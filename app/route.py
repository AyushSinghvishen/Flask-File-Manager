from flask import request, jsonify, send_from_directory
from . import auth, db
from .models import User, File
from . import create_app

app = create_app()

@auth.verify_password
def verify(username, password):
    user = User.query.filter_by(username=username).first()
    if user and user.check_password(password):
        return user
    return None

@app.route('/register', methods=['POST'])
def register():
    data = request.get_json()
    username = data.get('username')
    password = data.get('password')

    if not username or not password:
        return jsonify(message="Missing username or password"), 400

    if User.query.filter_by(username=username).first():
        return jsonify(message="Username already exists"), 400

    user = User(username=username)
    user.set_password(password)
    db.session.add(user)
    db.session.commit()
    return jsonify(message="User registered successfully"), 201

@app.route('/upload', methods=['POST'])
@auth.login_required
def upload_file():
    if 'file' not in request.files:
        return jsonify(message="No file part"), 400

    file = request.files['file']
    if file.filename == '':
        return jsonify(message="No selected file"), 400

    user = auth.current_user()
    filename = file.filename
    filepath = f"uploads/{filename}"
    file.save(filepath)

    new_file = File(filename=filename, users_table=user)
    db.session.add(new_file)
    db.session.commit()
    return jsonify(message=f"File '{filename}' uploaded successfully"), 201

@app.route('/files', methods=['GET'])
@auth.login_required
def list_files():
    user = auth.current_user()
    files = [{'id': f.id, 'filename': f.filename} for f in user.files_table]
    return jsonify(files=files)

@app.route('/download/<int:file_id>', methods=['GET'])
@auth.login_required
def download_file(file_id):
    user = auth.current_user()
    file = File.query.filter_by(id=file_id, user_id=user.id).first()
    if not file:
        return jsonify(message="File not found"), 404
    return send_from_directory('uploads', file.filename, as_attachment=True)
