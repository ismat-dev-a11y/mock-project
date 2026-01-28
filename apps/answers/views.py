from django.shortcuts import render
from rest_framework import generics, permissions
from .serializers import SubmissionStartSerializer, AnswerSubmitSerializers

class SubmissionStartView(generics.CreateAPIView):
  serializer_class = SubmissionStartSerializer
  permission_classes = [permissions.IsAuthenticated]

class AnswerSubmitView(generics.CreateAPIView):
  serializer_class = AnswerSubmitSerializers
  permission_classes = [permissions.IsAuthenticated]