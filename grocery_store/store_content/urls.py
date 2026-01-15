from django.urls import path
from . import views

app_name = "store_content"  

urlpatterns = [
    path("", views.index, name="index"),
    path("product/", views.product_list, name="product_list"),
    path("basket/", views.basket_view, name="basket"),
    path("accounts/register/", views.RegisterView, name="register"),
    path("accounts/login/", views.LoginView, name="login"),
    path("accounts/logout/", views.LogoutView, name="logout"),
    path("product/add/", views.product_add, name="product_add"),
    path("product/update/<int:product_id>/", views.product_update, name="product_update"),
    path("basket/add/<int:product_id>/", views.add_to_basket, name="add_to_basket"),
    path("basket/", views.basket_view, name="basket"),
    path("history/", views.history_view, name="history"),
    path("customer/", views.staff_customer_list, name="staff_customer_list"),
    path("customer/<int:user_id>/", views.staff_customer_items, name="staff_customer_items"),
]
