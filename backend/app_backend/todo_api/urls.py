""" from rest_framework.routers import DefaultRouter
from .views import ProjectViewSet, StatusViewSet, SubTaskViewSet, CommentViewSet

router = DefaultRouter()
router.register(r'projects', ProjectViewSet)
router.register(r'status', StatusViewSet)
router.register(r'subtasks', SubTaskViewSet)
router.register(r'comments', CommentViewSet)

urlpatterns = router.urls """