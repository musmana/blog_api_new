from rest_framework.routers import DefaultRouter
from django.urls import path
from .views import BlogViewSet, CommentViewSet

router = DefaultRouter()
router.register(r'blogs', BlogViewSet)
router.register(r'comments', CommentViewSet)

urlpatterns = router.urls

# Add nested comment POST URL
urlpatterns += [
    path('blogs/<int:blog_id>/comments/', CommentViewSet.as_view({'post': 'create'})),
]
