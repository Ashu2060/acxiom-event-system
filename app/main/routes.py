from flask import Blueprint, render_template, redirect, url_for, flash
from flask_login import login_required, current_user
from app.forms import AddMembershipForm, UpdateMembershipForm
from app.utils import admin_required
from app.services.membership_service import MembershipService

main = Blueprint('main', __name__)

@main.route('/dashboard')
@login_required
def dashboard():
    return render_template('main/dashboard.html', title='Dashboard')

@main.route('/membership/add', methods=['GET', 'POST'])
@login_required
@admin_required
def add_membership():
    form = AddMembershipForm()
    if form.validate_on_submit():
        # Delegate logic to Service Layer
        MembershipService.create_membership({
            'name': form.name.data,
            'email': form.email.data,
            'duration': form.duration.data
        })
        flash('New membership provisioned successfully.', 'success')
        return redirect(url_for('main.dashboard'))
        
    return render_template('main/add_membership.html', title='Add Membership', form=form)

@main.route('/membership/update', methods=['GET', 'POST'])
@login_required
def update_membership():
    form = UpdateMembershipForm()
    if form.validate_on_submit():
        MembershipService.update_membership(
            member_id=form.member_no.data, 
            extend=form.extend.data, 
            cancel=form.cancel.data
        )
        flash('Membership record updated.', 'success')
        return redirect(url_for('main.dashboard'))
        
    return render_template('main/update_membership.html', title='Update Membership', form=form)
  
  