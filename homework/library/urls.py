from django.urls import path
from . import views


urlpatterns = [
    path("", views.index, name="home"),
    path("create", views.add_book, name="create"),
    path("<int:pk>", views.BookDetailView.as_view(), name="more-book"),
    path("<int:pk>/update", views.BookUpdateView.as_view(), name="update-book"),
    path("<int:pk>/delete", views.BookDeleteView.as_view(), name="delete-book"),
    path('register/', views.register, name='register'),
]
