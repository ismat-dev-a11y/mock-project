from django.urls import path
from . import views

urlpatterns = [
    path('submission/start/', views.SubmissionStartView.as_view()),
    path('answer/submit', views.AnswerSubmitView.as_view())
]
