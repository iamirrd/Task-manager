from rest_framework import routers
from .api_views import ProjectViewSet, TaskViewSet, CommentViewSet , UserViewSet
from django.urls import path
from rest_framework_simplejwt.views import TokenObtainPairView , TokenRefreshView 
from .api_views import RegisterAPIView
from drf_spectacular.views import SpectacularAPIView , SpectacularSwaggerView , SpectacularRedocView



router = routers.DefaultRouter()

router.register(r'users', UserViewSet)
router.register(r'projects', ProjectViewSet)
router.register(r'tasks', TaskViewSet)
router.register(r'comments', CommentViewSet)

urlpatterns = router.urls   
urlpatterns += [
    path('token/'        , TokenObtainPairView.as_view()                     , name='token_obtain_pair'),
    path('token/refresh/', TokenRefreshView.as_view()                        , name='token_refresh'),
    path('register/'     , RegisterAPIView.as_view()                         , name='register'),
    path('swagger/'  , SpectacularSwaggerView.as_view() , name='swagger'),
    path('redoc/'    , SpectacularRedocView.as_view()   , name='redoc'),
    path('schema/'   , SpectacularAPIView.as_view()    , name='schema'),
] 



