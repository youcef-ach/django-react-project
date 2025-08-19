from django.urls import path
from . import views

urlpatterns = [
    path( "notes/" , views.createNoteView.as_view() ),
    path( "notes/delete/<int:pk>/" , views.deleteNoteView.as_view() )
]