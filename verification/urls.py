from django.urls import path
from . import views

urlpatterns = [
    path('', views.verify_nin, name='verify_nin'),
]

from django.contrib import admin

admin.site.site_header = "NCRA National Identity Management"
admin.site.site_title = "NCRA Admin Portal for Partners"
admin.site.index_title = "System Administration & Oversight"