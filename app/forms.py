from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, BooleanField, SelectField, SubmitField
from wtforms.validators import DataRequired, Length, Email, ValidationError

# NOTE: Validations are now server-side (Python), not just client-side (JS).
# This prevents malicious actors from bypassing HTML constraints.

class LoginForm(FlaskForm):
    username = StringField('Username', validators=[DataRequired(), Length(min=3, max=50)])
    password = PasswordField('Password', validators=[DataRequired()])
    submit = SubmitField('Sign In')

class AddMembershipForm(FlaskForm):
    name = StringField('Client Name', validators=[DataRequired(), Length(min=2, max=100)])
    email = StringField('Email Address', validators=[DataRequired(), Email(message="Invalid email format")])
    duration = SelectField('Duration', choices=[('6', '6 Months'), ('12', '1 Year'), ('24', '2 Years')], validators=[DataRequired()])
    submit = SubmitField('Create Membership')

class UpdateMembershipForm(FlaskForm):
    member_no = StringField('Membership ID', validators=[DataRequired(), Length(min=5, message="ID too short")])
    extend = BooleanField('Extend (6 Months)')
    cancel = BooleanField('Cancel Membership')
    submit = SubmitField('Update Record')

    # Custom Validator: Ensures logical consistency
    def validate_cancel(self, cancel):
        if self.extend.data and cancel.data:
            raise ValidationError('Logic Error: Cannot extend and cancel a membership simultaneously.')