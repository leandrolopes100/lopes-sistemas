from django.urls import path

from . import views

app_name = "paginas"

urlpatterns = [
    path("", views.pagina_inicial, name="inicio"),
    path("avaliar/", views.avaliar, name="avaliar"),
    path("robots.txt", views.RobotsView.as_view(), name="robots"),
    path("sitemap.xml", views.SitemapView.as_view(), name="sitemap"),
]
