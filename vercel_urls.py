from django.urls import path, include
from myapp import views
urlpatterns = [path('', views.index.__wrapped__, name='preview_home'), path('', include('Electronic.urls'))]
