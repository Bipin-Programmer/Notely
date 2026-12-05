from django.contrib import messages
from django.shortcuts import get_object_or_404, render, redirect
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth import login,logout
from django.views.decorators.http import require_POST

from note.models import Note
from .forms import SignUpForm, NoteForm, style_form_fields
from django.contrib.auth.decorators import login_required
# Create your views here.
def home(request):
    if request.method == 'POST':
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            login(request, form.get_user())
            messages.success(request, 'You have successfully logged in.')
            return redirect('note:home')
    else:
        form = AuthenticationForm()
    style_form_fields(form)
    context = {'form': form}
    if request.user.is_authenticated:
        context['notes'] = Note.objects.filter(user=request.user)
    return render(request, 'note/home.html', context)

def logout_view(request):
    logout(request)
    messages.success(request, 'You have successfully logged out.')
    return redirect('note:home')

def register(request):
    if request.method == 'POST':
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'You have successfully registered and logged in.')
            return redirect('note:home')
        else:
            messages.error(request, 'Please correct the error below.')
    else:
        form = SignUpForm()
    return render(request, 'note/register.html', {'form': form})

@login_required
def create_note(request):
    if request.method == 'POST':
        form = NoteForm(request.POST)
        if form.is_valid():
            note = form.save(commit=False)
            note.user = request.user
            note.save()
            messages.success(request, 'Note created successfully.')
            return redirect('note:home')
    else:
        form = NoteForm()
    return render(request, 'note/create_note.html', {'form': form})

@login_required
def view_notes(request):
    notes = Note.objects.filter(user=request.user)
    return render(request, 'note/view_notes.html', {'notes': notes})

@login_required
def note_detail(request, note_id):
    note = get_object_or_404(Note, id=note_id, user=request.user)
    return render(request, 'note/note_detail.html', {'note': note})

@login_required
def delete_note(request, note_id):
    note = Note.objects.get(id=note_id, user=request.user)
    note.delete()
    messages.success(request, 'Note deleted successfully.')
    return redirect('note:home')

@login_required
def edit_note(request, note_id):
    note = Note.objects.get(id=note_id, user=request.user)
    if request.method == 'POST':
        form = NoteForm(request.POST, instance=note)
        if form.is_valid():
            form.save()
            messages.success(request, 'Note updated successfully.')
            return redirect('note:home')
    else:
        form = NoteForm(instance=note)
    return render(request, 'note/edit_note.html', {'form': form})
