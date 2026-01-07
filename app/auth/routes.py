from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_user, logout_user, current_user
from app.forms import LoginForm
from app.models import User

auth = Blueprint('auth', __name__)

@auth.route('/', methods=['GET', 'POST'])
def login():
    if current_user.is_authenticated:
        return redirect(url_for('main.dashboard'))
    
    form = LoginForm()
    if form.validate_on_submit():
        if User.verify_password(form.username.data, form.password.data):
            user = User.get(form.username.data)
            login_user(user)
            flash(f'Authentication successful. Welcome, {user.id}.', 'success')
            
            # Safe redirect handling
            next_page = request.args.get('next')
            return redirect(next_page) if next_page else redirect(url_for('main.dashboard'))
        else:
            flash('Invalid credentials. Access denied.', 'danger')
            
    return render_template('auth/login.html', title='Secure Login', form=form)

@auth.route('/logout')
def logout():
    logout_user()
    flash('You have been logged out safely.', 'info')
    return redirect(url_for('auth.login'))