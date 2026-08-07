"""
Configuration des URLs pour le projet SunuMarket.

La liste `urlpatterns` fait correspondre les URLs aux vues (views).
Pour plus d'informations, consultez :
    https://docs.djangoproject.com/en/6.0/topics/http/urls/

Exemples :
Vues basées sur des fonctions
    1. Ajouter un import :  from my_app import views
    2. Ajouter une URL à urlpatterns :  path('', views.home, name='home')
Vues basées sur des classes
    1. Ajouter un import :  from other_app.views import Home
    2. Ajouter une URL à urlpatterns :  path('', Home.as_view(), name='home')
Inclure une autre configuration d'URLs
    1. Importer la fonction include() : from django.urls import include, path
    2. Ajouter une URL à urlpatterns :  path('blog/', include('blog.urls'))
"""
from django.contrib import admin  # Fournit l'interface d'administration de Django
from django.urls import path, include      # Fonction permettant de définir une route (URL -> vue)

# Liste des routes de l'application.
# Django parcourt cette liste dans l'ordre et utilise la première correspondance trouvée.
urlpatterns = [
    path('admin/', admin.site.urls),  # Toute URL commençant par /admin/ est dirigée vers l'interface d'administration Django
    path('api/', include('product.urls'))
]

handler404 = 'utils.error_views.handler404'
handler500 = 'utils.error_views.handler500'