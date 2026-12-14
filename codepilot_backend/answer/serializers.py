from rest_framework import serializers
from answer.models import Answer
from question.models import Question

class AnswerSerializer(serializers.ModelSerializer):

    class Meta:

        model=Answer

        fields="__all__"

        read_only_fields=["id","submission","question","feedback"]


    def validate_awarded_marks(self, value):

        question_id = self.context['view'].kwargs.get('question_id')

        try:
            question = Question.objects.get(id=question_id)

        except Question.DoesNotExist:
            raise serializers.ValidationError(
                "Question does not exist."
            )

        if value > question.maximum_mark:
            raise serializers.ValidationError(
                f"Awarded marks cannot exceed {question.maximum_mark}."
            )

        if value < 0:
            raise serializers.ValidationError(
                "Awarded marks cannot be negative."
            )

        return value
