from django.shortcuts import render
from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from rest_framework import generics, exceptions

# local
from .models import Test, Question
from .serializers import TestSerializers, QuestionSerializer, QuestionStudentSerializer, QuestionTeacherSerializer, TestPublishSerializer
from apps.users.permissions import IsMentor

class TestCreateView(generics.ListCreateAPIView):
  queryset = Test.objects.all()
  serializer_class = TestSerializers
  permission_classes = [IsAuthenticated, IsMentor]

class TestUpdateDeleteView(generics.RetrieveUpdateDestroyAPIView):
  queryset = Test.objects.all()
  serializer_class = TestSerializers
  permission_classes = [IsAuthenticated]

# adding question
class QuestionAddToTestView(generics.ListCreateAPIView):
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        test_id = self.kwargs.get('pk')
        return Question.objects.filter(test_id=test_id)

    def get_serializer_class(self):
        user = self.request.user
        if user.role == 'teacher':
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