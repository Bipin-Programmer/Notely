from django.contrib.auth.forms import UserCreationForm
from django import forms
from django.contrib.auth.models import User

from .models import Note

INPUT_CLASSES = (
    'w-full rounded-xl border border-slate-700 bg-slate-950/60 px-4 py-3 '
    'text-slate-100 placeholder-slate-500 outline-none transition '
    'focus:border-cyan-400 focus:ring-4 focus:ring-cyan-400/10'
)


def style_form_fields(form):
    for field in form.fields.values():
        field.widget.attrs['class'] = INPUT_CLASSES


class NoteForm(forms.ModelForm):
    class Meta:
        model = Note
        fields = ['title', 'content']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        style_form_fields(self)


class SignUpForm(UserCreationForm):
    email = forms.EmailField(required=True)
    first_name = forms.CharField(max_length=30, required=False)
    last_name = forms.CharField(max_length=30, required=False)

    class Meta:
        model = User
        fields = ('username', 'email', 'first_name', 'last_name', 'password1', 'password2')

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        style_form_fields(self)

