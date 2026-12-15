from allauth.account.forms import LoginForm, SignupForm


def add_bootstrap_classes(form):
    for field in form.fields.values():
        if field.widget.input_type == 'checkbox':
            field.widget.attrs['class'] = 'form-check-input'
        else:
            field.widget.attrs['class'] = 'form-control'


class FerrymanLoginForm(LoginForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        add_bootstrap_classes(self)


class FerrymanSignupForm(SignupForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        add_bootstrap_classes(self)
