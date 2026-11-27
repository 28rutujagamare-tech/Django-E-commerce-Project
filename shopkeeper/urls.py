from django.urls import path
from . import views
from django.contrib.auth.views import LogoutView

urlpatterns = [

    path('shopkeeper_login/',views.shopkeeper_login,name='shopkeeper_login'),
    path('shopkeeper_add/<int:id>/',views.shopkeeper_add,name='shopkeeper_add'),
    path('shopkeeper_sign',views.shopkeeper_sign,name='shopkeeper_sign'),
    path('shopkeeper_sign_or_login',views.shopkeeper_sign_or_login,name='shopkeeper_sign_or_login'),
    path('shopkeeper_update/<int:id>/<int:products_id>/',views.shopkeeper_update,name='shopkeeper_update'),
    path('shopkeeper_dashboard/<int:id>',views.shopkeeper_dashboard,name='shopkeeper_dashboard'),
    path('shopkeeper_product/<int:id>',views.shopkeeper_product,name='shopkeeper_product'),
    path('delete_product/<int:id>/delete/',views.delete_product,name='delete_product'),

]