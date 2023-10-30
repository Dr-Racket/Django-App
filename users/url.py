from django.urls import path
from . import views
from rest_framework_simplejwt.views import TokenRefreshView

urlpatterns = [
    path('token/', views.MyTokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('token/refresh', TokenRefreshView.as_view(), name='token_refresh'),
    path('user-info/', views.get_user_info, name='get_user_info'), 
    path('routes/', views.get_routes, name='get_routes'),

   

]
"""
path('postAlgorithm',views.postAlgorithm),
path('deleteAlgorithm', views.deleteAlgorithm),
"""