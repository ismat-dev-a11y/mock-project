from django.contrib import admin
from .models import Question, Test

@admin.register(Test)
class TestAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'title',
        'teacher',
        'duration_minutes',
        'is_active',
        'created_at'
    )

    list_filter = ('is_active', 'teacher')
    search_fields = ('title', 'teacher__email')
    ordering = ('-created_at',)

    list_editable = ('is_active',)

    readonly_fields = ('created_at',)

    fieldsets = (
        ('Basic Info', {
            'fields': ('title', 'teacher')
        }),
        ('Settings', {
            'fields': ('duration_minutes', 'is_active')
        }),
        ('Meta', {
            'fields': ('created_at',),
        }),
    )

@admin.register(Question)
class QuestionAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'test',
        'text',
        'correct_option',
        'created_at'
    )

    list_filter = ('correct_option', 'test')
    search_fields = ('text',)
    ordering = ('-created_at',)

    fieldsets = (
        ('Question', {
            'fields': ('test', 'text')
        }),
        ('Options', {
            'fields': (
                'option_a',
                'option_b',
                'option_c',
                'option_d',
                'correct_option'
            )
        }),
    )

