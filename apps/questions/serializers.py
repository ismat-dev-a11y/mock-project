from rest_framework import serializers
from .models import Test, Question

class TestSerializers(serializers.ModelSerializer):
  teacher_name = serializers.ReadOnlyField(source='teacher.user.username')
  formatted_duration = serializers.SerializerMethodField()
  class Meta:
    model = Test
    fields = ['title', 'teacher', 'teacher_name', 'duration_minutes', 'formatted_duration', 'is_active']
    read_only_fields = ['created_at']

  def validate_duration_minute(self, value):
    if not (5 <= value <= 100):
      raise serializers.ValidationError("Duration must be between 5 and 180")
    return value

  def get_formatted_duration(self, obj):
    hours = obj.duration_minutes // 60
    mins = obj.duration_minutes % 60
    if hours > 0:
      return f"{hours}h {mins}m" if mins > 0 else f"{hours}h"
    return f"{mins}m"

class QuestionSerializer(serializers.ModelSerializer):
    test_title = serializers.ReadOnlyField(source='test.title')

    options = serializers.SerializerMethodField()

    class Meta:
        model = Question
        fields = '__all__'
        extra_kwargs = {
           'test': {'read_only': True},
            'correct_option': {'write_only': True},
        }

    def get_options(self, obj):
        return {
            'A': obj.option_a,
            'B': obj.option_b,
            'C': obj.option_c,
            'D': obj.option_d,
        }

    def validate_text(self, value):
        if len(value) < 10:
            raise serializers.ValidationError("Question text is too short.")
        return value

class QuestionStudentSerializer(serializers.ModelSerializer):
    options = serializers.SerializerMethodField()

    class Meta:
        model = Question
        fields = ['id', 'text', 'options']

    def get_options(self, obj):
        return {
            'A': obj.option_a,
            'B': obj.option_b,
            'C': obj.option_c,
            'D': obj.option_d,
        }
class QuestionTeacherSerializer(serializers.ModelSerializer):
    test_title = serializers.ReadOnlyField(source='test.title')

    options = serializers.SerializerMethodField()

    class Meta:
        model = Question
        fields = '__all__'

    def get_options(self, obj):
        return {
            'A': obj.option_a,
            'B': obj.option_b,
            'C': obj.option_c,
            'D': obj.option_d,
        }

# test publish
class TestPublishSerializer(serializers.ModelSerializer):
    class Meta:
        model = Test
        fields = ['is_active']

    def validate_is_active(self, value):
        test = self.instance
        if value is True and test.questions.count() > 1:
           raise serializers.ValidationError('Test ni foallashtirish uchun kamida 1 ta test bulishi kerak')
        return value