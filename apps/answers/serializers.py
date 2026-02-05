from rest_framework import serializers
from .models import Answer, Submission
from django.utils import timezone

class SubmissionStartSerializer(serializers.ModelSerializer):
  class Meta:
    model = Submission
    fields = ['id', 'test', 'status', 'started_at']
    read_only_fields = ['id', 'status', 'started_at']

  def validate(self, attrs):
    request = self.context['request']
    student = request.user
    test = attrs['test']

    if Submission.objects.filter(student=student, test=test).exists():
      raise serializers.ValidationError(
        "Siz bu test ni allawachon boshlagansiz yoki topshirgansiz"
      )
    if not test.is_active:
      raise serializers.ValidationError(
        "Bu test hozir foal emas"
      )
    return attrs
  def create(self, validated_data):
    student = self.context['request'].user
    return Submission.objects.create(student=student, test=validated_data['test'], status='in_progress')

class AnswerSubmitSerializers(serializers.ModelSerializer):
  class Meta:
    model = Answer
    fields = ['submission', 'question', 'selected_option']
    read_only_fields = []

  def validate(self, attrs):
    submission = attrs['submission']
    question = attrs['question']
    selected_option = attrs['selected_option']
    now = timezone.now()

    if submission.status != 'in_progress':
      raise serializers.ValidationError(
        "Bu test allawachon yakunlangan"
      )
    request_user = self.context['request'].user
    if submission.student != request_user:
      raise serializers.ValidationError(
        "Bu submission siz ga tegishli emas"
      )
    if question.test != submission.test:
      raise serializers.ValidationError(
        "Savol bu test ga tegishli emas"
      )
    test_duration = submission.test.duration_minutes
    end_time = submission.started_at + timezone.timedelta(minutes=test_duration)
    if now > end_time:
      raise serializers.ValidationError(
        "Test vaqti tugagan, javob yuborib bo‘lmaydi."
      )
    return attrs