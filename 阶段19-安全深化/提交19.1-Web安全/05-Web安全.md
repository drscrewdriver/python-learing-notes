# Web安全编程指南

## 1. Flask安全配置

### 基础安全设置
```python
from flask import Flask, session
import os

app = Flask(__name__)

# 设置安全的密钥
app.secret_key = os.urandom(32)

# 安全配置
app.config.update(
    SESSION_COOKIE_HTTPONLY=True,
    SESSION_COOKIE_SECURE=True,
    SESSION_COOKIE_SAMESITE='Lax',
    PERMANENT_SESSION_LIFETIME=1800
)
```

### 常见漏洞防护
```python
from flask import request, redirect, escape

@app.route('/search')
def search():
    query = escape(request.args.get('q', ''))
    return f"<p>搜索: {query}</p>"

@app.route('/redirect')
def safe_redirect():
    url = request.args.get('next', '/')
    if url.startswith('/') and not url.startswith('//'):
        return redirect(url)
    return redirect('/')
```

## 2. Django安全特性

### settings.py配置
```python
SECRET_KEY = 'your-secret-key'
SECURE_SSL_REDIRECT = True
SESSION_COOKIE_SECURE = True
CSRF_COOKIE_SECURE = True
DEBUG = False

SECURE_HSTS_SECONDS = 31536000
SECURE_HSTS_INCLUDE_SUBDOMAINS = True
SECURE_CONTENT_TYPE_NOSNIFF = True

SESSION_COOKIE_AGE = 1800
SESSION_EXPIRE_AT_BROWSER_CLOSE = True
```

## 3. XSS预防

### Flask模板防护
```python
# Flask默认自动转义
@app.route('/user/<username>')
def profile(username):
    return render_template('profile.html', name=username)
```

```html
<!-- ✅ 安全 -->
<p>{{ name }}</p>

<!-- ❌ 危险 -->
<p>{{ name|safe }}</p>
```

### Django模板防护
```django
<!-- Django默认自动转义 -->
<h1>{{ user_input }}</h1>

<!-- 危险 -->
{{ user_input|safe }}
```

## 4. CSRF保护

### Flask-CSRF
```python
from flask_wtf import FlaskForm, CSRFProtect
from wtforms import StringField, SubmitField

csrf = CSRFProtect()

class MyForm(FlaskForm):
    name = StringField('姓名')
    submit = SubmitField('提交')

@app.route('/form', methods=['GET', 'POST'])
def form_example():
    form = MyForm()
    if form.validate_on_submit():
        return f"提交成功: {form.name.data}"
    return render_template('form.html', form=form)
```

```html
<form method="POST">
    {{ form.hidden_tag() }}
    {{ form.name.label }} {{ form.name() }}
    {{ form.submit() }}
</form>
```

### Django CSRF
```python
@csrf_protect
def api_view(request):
    if request.method == 'POST':
        return JsonResponse({'status': 'success'})
```

```html
{% csrf_token %}
<form method="post">
    <button type="submit">提交</button>
</form>
```

## 5. Session安全

### Flask Session管理
```python
@app.route('/login', methods=['POST'])
def login():
    user = verify_user(request.form['username'], request.form['password'])
    if user:
        session['user_id'] = user.id
        session['logged_in'] = True
        session.permanent = True
        return redirect('/dashboard')
    return '登录失败', 401

@app.route('/logout')
def logout():
    session.clear()
    return redirect('/')
```

### Django Session管理
```python
SESSION_COOKIE_AGE = 1800
SESSION_EXPIRE_AT_BROWSER_CLOSE = True

def user_login(request):
    user = authenticate(request, username=request.POST['username'],
                      password=request.POST['password'])
    if user:
        login(request, user)
        request.session.set_expiry(1800)
        return redirect('/dashboard')
```

## 6. 密码安全

### Flask密码哈希
```python
from werkzeug.security import generate_password_hash, check_password_hash

class User(db.Model):
    password_hash = db.Column(db.String(128))
    
    def set_password(self, password):
        self.password_hash = generate_password_hash(
            password, method='pbkdf2:sha256:600000'
        )
    
    def check_password(self, password):
        return check_password_hash(self.password_hash, password)
```

### Django密码管理
```python
user = User.objects.create_user(
    username='john',
    password='strongpassword123'
)

if user.check_password('strongpassword123'):
    print("密码正确")
```

## 7. 速率限制

### Flask-Limiter
```python
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address

limiter = Limiter(key_func=get_remote_address)

@app.route('/login', methods=['POST'])
@limiter.limit("5 per minute")
def login():
    return "Login attempt"

@app.route('/register', methods=['POST'])
@limiter.limit("3 per hour")
def register():
    return "Registration attempt"
```

### Django-Rate-Limiting
```python
from django_ratelimit.decorators import ratelimit

@ratelimit(key='ip', rate='5/m', block=True)
def api_view(request):
    return JsonResponse({'status': 'ok'})
```

## 8. 安全响应头

### Flask安全头
```python
@app.after_request
def security_headers(response):
    response.headers['X-Content-Type-Options'] = 'nosniff'
    response.headers['X-Frame-Options'] = 'DENY'
    response.headers['X-XSS-Protection'] = '1; mode=block'
    response.headers['Strict-Transport-Security'] = 'max-age=31536000'
    response.headers['Content-Security-Policy'] = "default-src 'self'"
    return response
```

### Django安全头
```python
SECURE_SSL_REDIRECT = True
SECURE_HSTS_SECONDS = 31536000
SECURE_HSTS_INCLUDE_SUBDOMAINS = True
SECURE_CONTENT_TYPE_NOSNIFF = True
SECURE_BROWSER_XSS_FILTER = True
SESSION_COOKIE_SECURE = True
CSRF_COOKIE_HTTPONLY = True
X_FRAME_OPTIONS = 'DENY'
```

## 安全检查清单

✅ 使用HTTPS（TLS/SSL）  
✅ 设置安全的Cookie属性  
✅ 启用CSRF保护  
✅ 用户输入转义  
✅ 强密码哈希  
✅ 实施速率限制  
✅ 配置安全响应头  
✅ 定期更新依赖  
✅ 禁用DEBUG模式  
✅ 参数化查询防SQL注入  
✅ 合理的Session过期  
✅ 输入验证  
