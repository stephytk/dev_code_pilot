from django.db.models import Sum
from django.core.exceptions import ValidationError

from answer.models import Answer
from question.models import Question

def update_total_marks(submission):

    answers = Answer.objects.filter(
        submission=submission
    )

    total_marks = sum(
        answer.awarded_marks for answer in answers
    )

    maximum_marks = Question.objects.filter(
        assessment=submission.assessment
    ).aggregate(
        total=Sum('maximum_mark')
    )['total'] or 0

    if total_marks > maximum_marks:
        raise ValidationError(
            "Total marks cannot exceed maximum assessment marks."
        )

    submission.total_marks = total_marks

    submission.save(update_fields=['total_marks'])