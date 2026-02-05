from django.shortcuts import render
from rest_framework import generics, viewsets
from rest_framework.permissions import IsAuthenticated
from rest_framework import generics, exceptions

# local
from .models import Test, Question
from .serializers import TestSerializers, QuestionSerializer, QuestionStudentSerializer, QuestionTeacherSerializer, TestPublishSerializer
from apps.users.permissions import IsMentor

class TestViewSetModel(viewsets.ModelViewSet):
  queryset = Test.objects.all()
  serializer_class = TestSerializers
  permission_classes = [IsAuthenticated, IsMentor]

# adding question
class QuestionAddToTestView(generics.ListCreateAPIView):
    serializer_class = QuestionSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        test_id = self.kwargs.get('pk')
        return Question.objects.filter(test_id=test_id)

    def get_serializer_class(self):
        if self.request.method == 'POST':
            return QuestionTeacherSerializer
        return QuestionStudentSerializer

    def perform_create(self, serializer):
        test_id = self.kwargs.get('pk')
        try:
            test = Test.objects.get(id=test_id, teacher=self.request.user)
        except Test.DoesNotExist:
            raise exceptions.PermissionDenied(
                "Siz faqat o'zingiz yaratgan testga savol qo'sha olasiz."
            )
        serializer.save(test=test)

class TestPublishView(generics.UpdateAPIView):
    serializer_class = TestPublishSerializer
    permission_classes = [IsAuthenticated]
    def get_object(self):
        test_id = self.kwargs.get('test_id')
        try:
            return Test.objects.get(id=test_id, teacher=self.request.user)
        except Test.DoesNotExist:
            raise exceptions.PermissionDenied('siz faqat uzingiz qushgan test ni foallashtira olasiz')

# watching active tests
class ActiveTestListView(generics.ListAPIView):
  serializer_class = TestSerializers
  permission_classes = [IsAuthenticated]

  def get_queryset(self):
      return Test.objects.filter(is_active=True)