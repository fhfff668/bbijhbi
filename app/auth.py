from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_user, logout_user, login_required, current_user
from .models import User
from . import db

auth_bp = Blueprint('auth', __name__, template_folder='templates')

@auth_bp.route('/register', methods=['GET', 'POST'])
def register():
    if current_user.is_authenticated:
        return redirect(url_for('main.index'))

    if request.method == 'POST':
        username = (request.form.get('username') or '').strip()
        email = (request.form.get('email') or '').strip().lower()
        password = request.form.get('password') or ''
        confirm = request.form.get('confirm') or ''

        if not username or not email or not password:
            flash('Заполните все поля', 'danger')
            return render_template('register.html', username=username, email=email)

        if password != confirm:
            flash('Пароли не совпадают', 'danger')
            return render_template('register.html', username=username, email=email)

        exists = User.query.filter((User.username == username) | (User.email == email)).first()
        if exists:
            flash('Пользователь с таким именем или email уже существует', 'danger')
            return render_template('register.html', username=username, email=email)

        user = User(username=username, email=email)
        user.set_password(password)
        db.session.add(user)
        db.session.commit()
        flash('Регистрация успешна! Теперь войдите.', 'success')
        return redirect(url_for('auth.login'))

    return render_template('register.html')

@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    if current_user.is_authenticated:
        return redirect(url_for('main.index'))

    if request.method == 'POST':
        login_field = (request.form.get('login') or '').strip()
        password = request.form.get('password') or ''
        user = User.query.filter((User.username == login_field) | (User.email == login_field.lower())).first()

        if user and user.check_password(password):
            remember = bool(request.form.get('remember'))
            login_user(user, remember=remember)
            flash('Вы вошли в систему.', 'success')
            return redirect(url_for('main.index'))
        else:
            flash('Неверные учётные данные', 'danger')

    return render_template('login.html')

@auth_bp.route('/logout')
@login_required
def logout():
    logout_user()
    flash('Вы вышли из системы.', 'info')
    return redirect(url_for('main.index'))
