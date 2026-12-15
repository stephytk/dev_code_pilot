from rest_framework import serializers
from answer.models import Answer

class AnswerSerializer(serializers.ModelSerializer):

    class Meta:

        model=Answer

        fields="__all__"

        read_only_fields=["id","submission","question"]


def validate_awarded_marks(self, value):

        question = self.instance.question

        if value > question.maximum_marks:
            raise serializers.ValidationError(
                f"Awarded marks cannot exceed {question.maximum_marks}."
            )

        if value < 0:
            raise serializers.ValidationError(
                "Awarded marks cannot be negative."
            )

        return value