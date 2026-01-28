from django.db import models
from apps.users.models import UserProfile
from apps.questions.models import Test, Question

class Submission(models.Model):
    STATUS_CHOICES = (
        ('in_progress', 'In Progress'),
        ('submitted', 'Submitted'),
    )

    student = models.ForeignKey(
        UserProfile,
        on_delete=models.CASCADE,
        related_name='submissions'
    )
    test = models.ForeignKey(
        Test,
        on_delete=models.CASCADE,
        related_name='submissions'
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='in_progress'
    )

    started_at = models.DateTimeField(auto_now_add=True)
    finished_at = models.DateTimeField(null=True, blank=True)

    score = models.PositiveIntegerField(default=0)

    def __str__(self):
        return f"{self.student} - {self.test}"

class Answer(models.Model):
    submission = models.ForeignKey(
        Submission,
        on_delete=models.CASCADE,
        related_name='answers'
    )
    question = models.ForeignKey(
        Question,
        on_delete=models.CASCADE
    )

    selected_option = models.CharField(
        max_length=1,
        choices=Question.OPTIONS
    )

    answered_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('submission', 'question')

    def __str__(self):
        return f"{self.submission.student} - {self.question.id}"
