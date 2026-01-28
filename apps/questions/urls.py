from django.urls import path
from . import views


urlpatterns = [
    path('test/create/', views.TestCreateView.as_view()),
    path('test/update/<int:pk>/', views.TestUpdateDeleteView.as_view()),
    path('question/add/<int:pk>/', views.QuestionAddToTestView.as_view()),
    path('test/active/<int:test_id>/', views.TestPublishView.as_view()),
    path('active/test/', views.ActiveTestListView.as_view())
]
