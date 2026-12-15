from submissions.models import Submission
from answer.models import Answer
from rest_framework import serializers
from django.db.models import Sum


class SubmissionSerializer(serializers.ModelSerializer):

    class Meta:

        model = Submission

        fields = "__all__"

        read_only_fields = ["id","student","assessment","start_time","created_at","updated_at"]

    def update_total_marks(submission):
        answers = Answer.objects.filter(
            submission=submission
        )

        total_marks = sum(
            answer.awarded_marks or 0
            for answer in answers
        )

        submission.total_marks = total_marks
        
        submission.save(update_fields=['total_marks'])