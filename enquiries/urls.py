from django.urls import path
from . import views

app_name = "enquiries"

urlpatterns = [
    path("book-trial/", views.book_trial, name="book_trial"),
    path("thanks/", views.thanks, name="thanks"),
]