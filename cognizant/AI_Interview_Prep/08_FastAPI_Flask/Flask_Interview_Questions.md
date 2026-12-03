# Flask Interview Questions - Complete Guide

## 📋 Table of Contents
1. [Basics (Q1-Q15)](#basics)
2. [Routing & Views (Q16-Q25)](#routing--views)
3. [Templates & Forms (Q26-Q35)](#templates--forms)
4. [Database & ORM (Q36-Q45)](#database--orm)
5. [Authentication & Security (Q46-Q55)](#authentication--security)
6. [Advanced Topics (Q56-Q65)](#advanced-topics)
7. [Production & Deployment (Q66-Q75)](#production--deployment)

---

## Basics

### Q1: What is Flask and why is it called a micro-framework?

**Answer**:

Flask is a lightweight Python web framework that provides the essentials for web development without forcing specific tools or libraries.

**Why "micro"**:
- **Minimal core**: Only provides routing, request/response handling, templating
- **No built-in ORM**: Use any database library (SQLAlchemy, Peewee, etc.)
- **No form validation**: Add Flask-WTF if needed
- **Extensible**: Add features through extensions
- **Not "micro" in functionality**: Can build full-featured applications

**Core components**:
```python
from flask import Flask

app = Flask(__name__)

@app.route('/')
def hello():
    return 'Hello World'

if __name__ == '__main__':
    app.run()
```

---

### Q2: What is WSGI and how does Flask use it?

**Answer**:

**WSGI** (Web Server Gateway Interface) is a specification that describes how web servers communicate with Python web applications.

**How it works**:
```
Client → Web Server (Nginx) → WSGI Server (Gunicorn) → Flask App
```

**WSGI Application**:
```python
# Flask app is a WSGI application
def application(environ, start_response):
    # environ: dict with request data
    # start_response: function to send response
    status = '200 OK'
    headers = [('Content-Type', 'text/plain')]
    start_response(status, headers)
    return [b'Hello World']

# Flask handles this for you
app = Flask(__name__)
# app is a WSGI callable
```

**Production setup**:
```bash
# Using Gunicorn (WSGI server)
gunicorn -w 4 -b 0.0.0.0:8000 myapp:app

# -w 4: 4 worker processes
# -b: bind to address
# myapp:app: module:application
```

---

### Q3: Explain Flask application context and request context

**Answer**:

Flask uses contexts to make certain variables globally accessible during request handling.

**Application Context**:
- Active during request handling and CLI commands
- Provides access to `current_app` and `g`

**Request Context**:
- Active during request handling only
- Provides access to `request` and `session`

**Example**:
```python
from flask import Flask, g, request, current_app

app = Flask(__name__)

@app.before_request
def before_request():
    # Request context is active
    g.user = get_user_from_session()
    print(request.method)  # GET, POST, etc.
    print(current_app.name)  # Application name

@app.route('/profile')
def profile():
    # Both contexts are active
    user = g.user  # From application context
    method = request.method  # From request context
    return f'User: {user}, Method: {method}'

# Manual context management
with app.app_context():
    # Application context active
    print(current_app.name)

with app.test_request_context('/'):
    # Both contexts active
    print(request.path)
```

---

### Q4: What is the difference between `app.route()` and `app.add_url_rule()`?

**Answer**:

Both register routes, but `app.route()` is a decorator while `add_url_rule()` is a method.

**Using decorator**:
```python
@app.route('/users/<int:user_id>')
def get_user(user_id):
    return f'User {user_id}'
```

**Using add_url_rule**:
```python
def get_user(user_id):
    return f'User {user_id}'

app.add_url_rule('/users/<int:user_id>', 'get_user', get_user)
```

**When to use add_url_rule**:
- Dynamic route registration
- Class-based views
- Registering routes from configuration

**Example**:
```python
# Dynamic routes from config
routes = [
    ('/api/v1/users', 'users', get_users),
    ('/api/v1/posts', 'posts', get_posts),
]

for path, endpoint, view_func in routes:
    app.add_url_rule(path, endpoint, view_func)
```

---

### Q5: How do you handle different HTTP methods in Flask?

**Answer**:

**Method 1: Using methods parameter**:
```python
@app.route('/users', methods=['GET', 'POST'])
def users():
    if request.method == 'POST':
        # Create user
        data = request.get_json()
        return jsonify({'message': 'User created'}), 201
    else:
        # Get users
        return jsonify({'users': get_all_users()})
```

**Method 2: Separate routes**:
```python
@app.route('/users', methods=['GET'])
def get_users():
    return jsonify({'users': get_all_users()})

@app.route('/users', methods=['POST'])
def create_user():
    data = request.get_json()
    return jsonify({'message': 'User created'}), 201
```

**Method 3: MethodView (class-based)**:
```python
from flask.views import MethodView

class UserAPI(MethodView):
    def get(self):
        return jsonify({'users': get_all_users()})
    
    def post(self):
        data = request.get_json()
        return jsonify({'message': 'User created'}), 201

app.add_url_rule('/users', view_func=UserAPI.as_view('users'))
```

---

### Q6: What is `url_for()` and why is it useful?

**Answer**:

`url_for()` generates URLs for view functions, making your code more maintainable.

**Benefits**:
- URL changes don't break code
- Handles URL building with parameters
- Works with blueprints
- Generates absolute URLs when needed

**Examples**:
```python
from flask import url_for

@app.route('/')
def index():
    return 'Home'

@app.route('/user/<username>')
def profile(username):
    return f'Profile: {username}'

@app.route('/post/<int:post_id>')
def show_post(post_id):
    return f'Post {post_id}'

# Using url_for
with app.test_request_context():
    print(url_for('index'))  # /
    print(url_for('profile', username='john'))  # /user/john
    print(url_for('show_post', post_id=123))  # /post/123
    
    # With query parameters
    print(url_for('index', page=2))  # /?page=2
    
    # Absolute URL
    print(url_for('index', _external=True))  # http://localhost:5000/
```

**In templates**:
```html
<a href="{{ url_for('profile', username='john') }}">Profile</a>
<a href="{{ url_for('show_post', post_id=123) }}">Post</a>
```

---

### Q7: Explain Flask's request object

**Answer**:

The `request` object contains all information about the current HTTP request.

**Common attributes**:
```python
from flask import request

@app.route('/demo', methods=['GET', 'POST'])
def demo():
    # HTTP method
    method = request.method  # 'GET', 'POST', etc.
    
    # URL components
    url = request.url  # Full URL
    path = request.path  # /demo
    base_url = request.base_url  # Without query string
    
    # Query parameters
    page = request.args.get('page', 1, type=int)  # ?page=2
    all_args = request.args.to_dict()
    
    # Form data
    username = request.form.get('username')
    all_form = request.form.to_dict()
    
    # JSON data
    data = request.get_json()  # Parses JSON body
    
    # Files
    file = request.files.get('upload')
    if file:
        file.save('/path/to/save')
    
    # Headers
    auth = request.headers.get('Authorization')
    content_type = request.headers.get('Content-Type')
    
    # Cookies
    session_id = request.cookies.get('session_id')
    
    # Client info
    ip = request.remote_addr
    user_agent = request.user_agent
    
    return 'OK'
```

---

### Q8: How do you handle file uploads in Flask?

**Answer**:

**Basic file upload**:
```python
from flask import Flask, request, redirect, url_for
from werkzeug.utils import secure_filename
import os

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = '/path/to/uploads'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max

ALLOWED_EXTENSIONS = {'txt', 'pdf', 'png', 'jpg', 'jpeg', 'gif'}

def allowed_file(filename):
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@app.route('/upload', methods=['POST'])
def upload_file():
    # Check if file is in request
    if 'file' not in request.files:
        return 'No file part', 400
    
    file = request.files['file']
    
    # Check if file is selected
    if file.filename == '':
        return 'No selected file', 400
    
    # Validate and save
    if file and allowed_file(file.filename):
        filename = secure_filename(file.filename)
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(filepath)
        return 'File uploaded successfully', 200
    
    return 'Invalid file type', 400
```

**Multiple files**:
```python
@app.route('/upload-multiple', methods=['POST'])
def upload_multiple():
    files = request.files.getlist('files')
    
    for file in files:
        if file and allowed_file(file.filename):
            filename = secure_filename(file.filename)
            file.save(os.path.join(app.config['UPLOAD_FOLDER'], filename))
    
    return f'{len(files)} files uploaded', 200
```

**HTML form**:
```html
<form method="POST" action="/upload" enctype="multipart/form-data">
    <input type="file" name="file">
    <input type="submit" value="Upload">
</form>

<!-- Multiple files -->
<form method="POST" action="/upload-multiple" enctype="multipart/form-data">
    <input type="file" name="files" multiple>
    <input type="submit" value="Upload">
</form>
```

---

### Q9: What are Flask Blueprints and why use them?

**Answer**:

Blueprints organize Flask applications into modular components.

**Benefits**:
- Code organization
- Reusable components
- URL prefixes
- Separate templates/static files
- Team collaboration

**Example structure**:
```
myapp/
├── __init__.py
├── auth/
│   ├── __init__.py
│   ├── routes.py
│   └── templates/
├── blog/
│   ├── __init__.py
│   ├── routes.py
│   └── templates/
└── api/
    ├── __init__.py
    └── routes.py
```

**Creating a blueprint**:
```python
# auth/routes.py
from flask import Blueprint, render_template, request

auth_bp = Blueprint('auth', __name__, url_prefix='/auth')

@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        # Handle login
        pass
    return render_template('auth/login.html')

@auth_bp.route('/logout')
def logout():
    # Handle logout
    return redirect(url_for('index'))
```

**Registering blueprints**:
```python
# __init__.py
from flask import Flask

def create_app():
    app = Flask(__name__)
    
    # Register blueprints
    from .auth.routes import auth_bp
    from .blog.routes import blog_bp
    from .api.routes import api_bp
    
    app.register_blueprint(auth_bp)
    app.register_blueprint(blog_bp, url_prefix='/blog')
    app.register_blueprint(api_bp, url_prefix='/api/v1')
    
    return app
```

**Using url_for with blueprints**:
```python
url_for('auth.login')  # /auth/login
url_for('blog.index')  # /blog/
url_for('api.users')   # /api/v1/users
```

---

### Q10: How do you handle errors in Flask?

**Answer**:

**Method 1: Error handlers**:
```python
@app.errorhandler(404)
def not_found(error):
    return render_template('404.html'), 404

@app.errorhandler(500)
def internal_error(error):
    db.session.rollback()  # Rollback any failed transactions
    return render_template('500.html'), 500

@app.errorhandler(Exception)
def handle_exception(error):
    # Log the error
    app.logger.error(f'Unhandled exception: {error}')
    return 'Internal Server Error', 500
```

**Method 2: Custom exceptions**:
```python
class InvalidUsage(Exception):
    status_code = 400
    
    def __init__(self, message, status_code=None, payload=None):
        super().__init__()
        self.message = message
        if status_code is not None:
            self.status_code = status_code
        self.payload = payload
    
    def to_dict(self):
        rv = dict(self.payload or ())
        rv['message'] = self.message
        return rv

@app.errorhandler(InvalidUsage)
def handle_invalid_usage(error):
    response = jsonify(error.to_dict())
    response.status_code = error.status_code
    return response

# Usage
@app.route('/users/<int:user_id>')
def get_user(user_id):
    user = User.query.get(user_id)
    if not user:
        raise InvalidUsage('User not found', status_code=404)
    return jsonify(user.to_dict())
```

**Method 3: abort()**:
```python
from flask import abort

@app.route('/admin')
def admin():
    if not current_user.is_admin:
        abort(403)  # Forbidden
    return render_template('admin.html')
```

---

## Routing & Views

### Q11: Explain URL converters in Flask

**Answer**:

URL converters extract and convert values from URLs.

**Built-in converters**:
```python
# string (default): accepts any text without slashes
@app.route('/user/<username>')
def show_user(username):
    return f'User: {username}'

# int: accepts positive integers
@app.route('/post/<int:post_id>')
def show_post(post_id):
    return f'Post: {post_id}'

# float: accepts positive floating point values
@app.route('/price/<float:amount>')
def show_price(amount):
    return f'Price: ${amount:.2f}'

# path: like string but accepts slashes
@app.route('/files/<path:filepath>')
def show_file(filepath):
    return f'File: {filepath}'

# uuid: accepts UUID strings
@app.route('/object/<uuid:id>')
def show_object(id):
    return f'Object: {id}'
```

**Custom converter**:
```python
from werkzeug.routing import BaseConverter

class ListConverter(BaseConverter):
    def to_python(self, value):
        return value.split(',')
    
    def to_url(self, values):
        return ','.join(str(v) for v in values)

app.url_map.converters['list'] = ListConverter

@app.route('/tags/<list:tags>')
def show_tags(tags):
    # /tags/python,flask,web
    # tags = ['python', 'flask', 'web']
    return f'Tags: {tags}'
```

---

### Q12: What are Flask's before_request and after_request hooks?

**Answer**:

These hooks run before and after each request.

**before_request**:
```python
@app.before_request
def before_request():
    # Runs before every request
    g.user = get_current_user()
    g.start_time = time.time()
    
    # Can return response to short-circuit
    if not g.user and request.endpoint != 'login':
        return redirect(url_for('login'))

@app.before_first_request
def before_first_request():
    # Runs only once before first request
    initialize_database()
```

**after_request**:
```python
@app.after_request
def after_request(response):
    # Runs after every request
    # Must return response object
    
    # Add headers
    response.headers['X-Request-ID'] = generate_request_id()
    
    # Log request duration
    duration = time.time() - g.start_time
    app.logger.info(f'Request took {duration:.2f}s')
    
    return response
```

**teardown_request**:
```python
@app.teardown_request
def teardown_request(exception):
    # Runs after request, even if exception occurred
    # Used for cleanup
    
    if hasattr(g, 'db'):
        g.db.close()
```

**Complete example**:
```python
@app.before_request
def log_request():
    app.logger.info(f'{request.method} {request.path}')

@app.after_request
def add_security_headers(response):
    response.headers['X-Content-Type-Options'] = 'nosniff'
    response.headers['X-Frame-Options'] = 'DENY'
    return response

@app.teardown_request
def cleanup(exception):
    if exception:
        app.logger.error(f'Request failed: {exception}')
    # Cleanup resources
```

---

## Templates & Forms

### Q13: How does Jinja2 templating work in Flask?

**Answer**:

Jinja2 is Flask's default template engine.

**Basic template**:
```html
<!-- templates/base.html -->
<!DOCTYPE html>
<html>
<head>
    <title>{% block title %}{% endblock %}</title>
</head>
<body>
    <nav>
        <a href="{{ url_for('index') }}">Home</a>
        <a href="{{ url_for('about') }}">About</a>
    </nav>
    
    {% block content %}{% endblock %}
    
    <footer>
        &copy; 2026 My App
    </footer>
</body>
</html>
```

**Child template**:
```html
<!-- templates/index.html -->
{% extends "base.html" %}

{% block title %}Home{% endblock %}

{% block content %}
    <h1>Welcome {{ user.name }}</h1>
    
    {% if user.is_admin %}
        <a href="{{ url_for('admin') }}">Admin Panel</a>
    {% endif %}
    
    <ul>
    {% for post in posts %}
        <li>
            <a href="{{ url_for('show_post', post_id=post.id) }}">
                {{ post.title }}
            </a>
        </li>
    {% else %}
        <li>No posts yet.</li>
    {% endfor %}
    </ul>
{% endblock %}
```

**Rendering templates**:
```python
from flask import render_template

@app.route('/')
def index():
    user = get_current_user()
    posts = get_recent_posts()
    return render_template('index.html', user=user, posts=posts)
```

**Template filters**:
```html
{{ user.name|upper }}
{{ post.created_at|date('%Y-%m-%d') }}
{{ text|truncate(100) }}
{{ price|round(2) }}
```

**Custom filters**:
```python
@app.template_filter('reverse')
def reverse_filter(s):
    return s[::-1]

# Usage in template
{{ "hello"|reverse }}  # olleh
```

---

### Q14: How do you handle forms in Flask?

**Answer**:

**Method 1: Manual form handling**:
```python
from flask import request, redirect, url_for

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form.get('username')
        email = request.form.get('email')
        password = request.form.get('password')
        
        # Validate
        if not username or not email or not password:
            return render_template('register.html', error='All fields required')
        
        # Create user
        user = User(username=username, email=email)
        user.set_password(password)
        db.session.add(user)
        db.session.commit()
        
        return redirect(url_for('login'))
    
    return render_template('register.html')
```

**Method 2: Flask-WTF**:
```python
from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField
from wtforms.validators import DataRequired, Email, Length

class RegistrationForm(FlaskForm):
    username = StringField('Username', 
                          validators=[DataRequired(), Length(min=3, max=20)])
    email = StringField('Email', 
                       validators=[DataRequired(), Email()])
    password = PasswordField('Password', 
                            validators=[DataRequired(), Length(min=8)])
    submit = SubmitField('Register')

@app.route('/register', methods=['GET', 'POST'])
def register():
    form = RegistrationForm()
    
    if form.validate_on_submit():
        user = User(username=form.username.data, email=form.email.data)
        user.set_password(form.password.data)
        db.session.add(user)
        db.session.commit()
        return redirect(url_for('login'))
    
    return render_template('register.html', form=form)
```

**Template with Flask-WTF**:
```html
<form method="POST">
    {{ form.hidden_tag() }}
    
    <div>
        {{ form.username.label }}
        {{ form.username(class='form-control') }}
        {% if form.username.errors %}
            <ul>
            {% for error in form.username.errors %}
                <li>{{ error }}</li>
            {% endfor %}
            </ul>
        {% endif %}
    </div>
    
    <div>
        {{ form.email.label }}
        {{ form.email(class='form-control') }}
    </div>
    
    <div>
        {{ form.password.label }}
        {{ form.password(class='form-control') }}
    </div>
    
    {{ form.submit(class='btn btn-primary') }}
</form>
```

---

## Database & ORM

### Q15: How do you use SQLAlchemy with Flask?

**Answer**:

**Setup**:
```python
from flask import Flask
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///app.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)
```

**Define models**:
```python
from datetime import datetime

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relationship
    posts = db.relationship('Post', backref='author', lazy=True)
    
    def __repr__(self):
        return f'<User {self.username}>'

class Post(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    content = db.Column(db.Text, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
```

**CRUD operations**:
```python
# Create
@app.route('/users', methods=['POST'])
def create_user():
    data = request.get_json()
    user = User(username=data['username'], email=data['email'])
    db.session.add(user)
    db.session.commit()
    return jsonify({'id': user.id}), 201

# Read
@app.route('/users/<int:user_id>')
def get_user(user_id):
    user = User.query.get_or_404(user_id)
    return jsonify({
        'id': user.id,
        'username': user.username,
        'email': user.email
    })

# Update
@app.route('/users/<int:user_id>', methods=['PUT'])
def update_user(user_id):
    user = User.query.get_or_404(user_id)
    data = request.get_json()
    user.username = data.get('username', user.username)
    user.email = data.get('email', user.email)
    db.session.commit()
    return jsonify({'message': 'Updated'})

# Delete
@app.route('/users/<int:user_id>', methods=['DELETE'])
def delete_user(user_id):
    user = User.query.get_or_404(user_id)
    db.session.delete(user)
    db.session.commit()
    return '', 204

# Query examples
users = User.query.all()
user = User.query.filter_by(username='john').first()
users = User.query.filter(User.email.like('%@gmail.com')).all()
users = User.query.order_by(User.created_at.desc()).limit(10).all()
```

---

*Continue to next sections...*

**Note**: This is Part 1 of Flask Interview Questions. The document continues with sections on Authentication & Security, Advanced Topics, and Production & Deployment.

---

## Quick Reference

### Common Patterns

**Application Factory**:
```python
def create_app(config_name):
    app = Flask(__name__)
    app.config.from_object(config[config_name])
    
    db.init_app(app)
    login_manager.init_app(app)
    
    from .main import main as main_blueprint
    app.register_blueprint(main_blueprint)
    
    return app
```

**Configuration**:
```python
class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'hard-to-guess'
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL')

class DevelopmentConfig(Config):
    DEBUG = True

class ProductionConfig(Config):
    DEBUG = False

config = {
    'development': DevelopmentConfig,
    'production': ProductionConfig
}
```

---

*Content based on Flask 3.x documentation and 2025/2026 best practices*
