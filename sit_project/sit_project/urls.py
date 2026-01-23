from django.contrib import admin
from django.urls import path
from sit_app.views import index
from sit_app import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', index, name='index'),
    path('product_sales/', views.product_sales_view, name='product_sales'),
]