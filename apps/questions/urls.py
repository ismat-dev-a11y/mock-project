from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views
router = DefaultRouter()
router.register(r'tests', views.TestViewSetModel, basename='user')

urlpatterns = [
    path('', include(router.urls)),
    path('question/add/<int:pk>/', views.QuestionAddToTestView.as_view()),
    path('test/active/<int:test_id>/', views.TestPublishView.as_view()),
    path('active/test/', views.ActiveTestListView.as_view())
]
