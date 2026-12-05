from django.urls import path
from . import views
app_name = 'note'
urlpatterns = [
    path('', views.home, name='home'),
    path('logout/', views.logout_view, name='logout'),
    path('register/', views.register, name='register'),
    path('create_note/', views.create_note, name='create_note'),
    path('view_notes/', views.view_notes, name='view_notes'),
    path('notes/<int:note_id>/', views.note_detail, name='note_detail'),
    path('delete_note/<int:note_id>/', views.delete_note, name='delete_note'),
    path('edit_note/<int:note_id>/', views.edit_note, name='edit_note')
]