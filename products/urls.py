from django.urls import path
from . import views
urlpatterns = [
    path('home',views.home,name='home'),
    path('signin',views.signin ,name='signin'),
    path('login',views.user_login ,name='login'),
    path('product',views.Product_view,name='product'),
    path('product_detail/<int:id>/', views.product_detail, name='product_detail'),
    path('add_to_cart/<int:id>/',views.add_to_cart,name='add_to_cart'),
    path('cart/',views.cart,name='cart'),
    path('female',views.female,name='female'),
    path('male',views.male,name='male'),
    path('kid',views.kid,name='kid'),
    path('buy/<int:id>',views.buy,name='buy'),
    path('',views.customer,name='customer'),
    path('customer_sign_or_login',views.customer_sign_or_login,name='customer_sign_or_login'),
    path('payment_success/',views.payment_success,name='payment_success'),
    path('search/',views.search,name='search'),
    path("download_invoice/<int:id>/",views.download_invoice,name="download_invoice"),

]