from django.contrib import admin
from .models import Answer, Submission

@admin.register(Submission)
class SubmissionAdmin(admin.ModelAdmin):
  list_display = (
    'id',
    'student',
    'test',
    'status',
    'started_at',
    'finished_at',
    'score'
  )
  list_filter = ('score', 'student')
  search_fields = ('student__email', 'status')
  ordering = ('-finished_at',)

  list_editable = ('status',)
  readonly_fields = ('finished_at',)

  fieldsets = (
    ('Basic Info', {
      'fields': ('test', 'student')
    }),
    ('Meta', {
      'fields': ('finished_at',)
    })
  )

@admin.register(Answer)
class AnswerAdmin(admin.ModelAdmin):
  list_display = (
    'submission',
    'question',
    'selected_option',
    'answered_at'
  )
  list_filter = ['question']
  search_fields = ['submission']
  ordering = ['answered_at']
  