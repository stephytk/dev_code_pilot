from rest_framework import serializers
from .models import Question

class QuestionSerializers(serializers.ModelSerializer):
    class Meta:
        model = Question
        fields = '__all__'
        read_only_fields = ['id', 'created_at', 'updated_at']


    # def validate_awarded_marks(self, value):

    #     question = self.initial_data.get('question')

    #     if question:
    #         question_obj = Question.objects.get(id=id)

    #         if value > question_obj.maximum_mark:
    #             raise serializers.ValidationError(
    #                 f"Marks cannot exceed {question_obj.maximum_mark}"
    #             )

    #     return value