from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views


router = DefaultRouter()
router.register('articles', views.ArticleViewSet)

urlpatterns = [
    path('articles', views.article_list,
         name='article_list'),

    path('articles/create', views.article_create,
         name='article_create'),

    path('articles/<int:pk>/edit', views.article_edit,
         name='article_edit'),

    path('api/', include(router.urls)),
]