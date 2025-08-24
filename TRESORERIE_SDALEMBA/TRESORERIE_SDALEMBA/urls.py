"""
URL configuration for TRESORERIE_SDALEMBA project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from App_SdaLembaTresorerie.views import ajouter_don
from django.urls import path #url pour le telechargement de fichier excl
from App_SdaLembaTresorerie import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path ('rapport_excel/', views.rapport_excel, name='rapport_excel'), #url pour le telechargement de fichier excl#
    path('ajouter_don/', ajouter_don, name='ajouter_don'),
    path('liste_dons/', ajouter_don, name='liste_dons'),
    
]

