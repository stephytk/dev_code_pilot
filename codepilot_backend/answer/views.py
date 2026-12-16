from django.shortcuts import render,get_object_or_404
from answer.models import  Answer
from rest_framework.generics import CreateAPIView,ListAPIView,UpdateAPIView
from answer.models import Answer
from answer.serializers import AnswerSerializer,AnswerEvaluationSerializer
from rest_framework import authentication,permissions
# from assessments.permissions import AdminOnly
from submissions.models import Submission
from answer.permissions import StudentOnly,AdminOnly
from question.serializers import QuestionSerializers
from question.models import Question
from rest_framework.exceptions import ValidationError

# Create your views here.

class AnswerCreateView(CreateAPIView):
    authentication_classes=[authentication.TokenAuthentication]
    permission_classes=[StudentOnly]
    serializer_class=AnswerSerializer
    queryset=Answer.objects.all()

    def perform_create(self, serializer):

        submission = get_object_or_404(
            Submission,
            id=self.kwargs["submission_id"],
            student=self.request.user
        )

        question = get_object_or_404(

            Question,
            id=self.kwargs["question_id"]
        )

        if Answer.objects.filter(
        submission=submission,
        question=question
        ).exists():
            raise ValidationError(
            "Answer already submitted for this question."
        )

        serializer.save(
            submission=submission,
            question=question       
        )

class AnswerListView(ListAPIView):
    authentication_classes=[authentication.TokenAuthentication]
    permission_classes=[StudentOnly]
    queryset=Question.objects.all()
    serializer_class=QuestionSerializers


class AnswerUpdateView(UpdateAPIView):
    authentication_classes=[authentication.TokenAuthentication]
    permission_classes=[StudentOnly]
    
    serializer_class=AnswerSerializer

    def get_queryset(self):
        return  Answer.objects.filter(
            submission__student=self.request.user
        )
    

    
class AnswerEvaluationView(UpdateAPIView):

    authentication_classes = [authentication.TokenAuthentication]
    permission_classes = [AdminOnly]

    serializer_class = AnswerEvaluationSerializer
    queryset = Answer.objects.all()


