from django.urls import path
from Novels import views

urlpatterns = [
    path("", views.home, name="home"),
    path("about/", views.about_us, name="about_us"),
    path("categories/", views.categories, name="categories"),
    path("error/", views.error, name="error"),
    path("discounts/", views.discounts, name="discounts"),
    path("book_detail/", views.book_detail, name="book_detail"),
    path("login/", views.login, name="login"),
    path("contact/", views.contact, name="contact"),

   
    path("category/<str:category_name>/", views.category_view, name="category_view"),
]