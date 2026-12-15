from rest_framework import serializers
from answer.models import Answer
from question.models import Question

class AnswerSerializer(serializers.ModelSerializer):

    class Meta:

        model=Answer

        fields="__all__"


        read_only_fields=["id","submission","question","awarded_marks","feedback"]


class AnswerEvaluationSerializer(serializers.ModelSerializer):
    class Meta:
        model=Answer
        fields=["id","awarded_marks","feedback"]
        read_only_fields=["id"]

    def validate_awarded_marks(self, value):

        question = self.instance.question

        if value > question.maximum_mark:
            raise serializers.ValidationError(
                f"Awarded marks cannot exceed {question.maximum_mark}."
            )
        if value < 0:
            raise serializers.ValidationError(
                "Awarded marks cannot negative."
            )

        return value