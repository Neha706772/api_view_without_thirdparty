from django.contrib import admin
from django.urls import path
from api import views
urlpatterns = [
    path('admin/', admin.site.urls),
    path('studapi/',views.studentapi),
    path('studapi/<int:pk>/',views.studentapi)
],l,