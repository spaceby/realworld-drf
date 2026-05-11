from django.urls import include, path
from rest_framework.routers import SimpleRouter

from rest_framework_nested.routers import NestedSimpleRouter

from . import views

app_name = 'articles'

router = SimpleRouter(trailing_slash=False)
router.register('articles/feed', viewset=views.ArticleFeedViewSet, basename='articles-feed')
router.register('articles', viewset=views.ArticleViewSet, basename='articles')

articles_router = NestedSimpleRouter(router, 'articles', lookup='article')
articles_router.register('comments', views.CommentViewSet, basename='comments')

urlpatterns = [
    path('tags', views.tags, name='tags'),
    path('', include(router.urls)),
    path('', include(articles_router.urls)),
]
