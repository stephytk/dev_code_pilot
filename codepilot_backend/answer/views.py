from django.shortcuts import render,get_object_or_404
from answer.models import  Answer
from rest_framework.generics import CreateAPIView,ListAPIView,UpdateAPIView
from answer.models import Answer
from answer.serializers import AnswerSerializer
from rest_framework import authentication,permissions
# from assessments.permissions import AdminOnly
from submissions.models import Submission
from answer.permissions import StudentOnly
from question.serializers import QuestionSerializers
from question.models import Question
from rest_framework.exceptions import ValidationError
# Create your views here.
class AnswerCreateView(CreateAPIView):
    authentication_classes=[authentication.TokenAuthentication]
    permission_classes=[StudentOnly]
    serializer_class=AnswerSerializer
    queryset=Answer.objects.all()

    class AnswerCreateView(CreateAPIView):
        authentication_classes=[authentication.TokenAuthentication]
        permission_classes=[StudentOnly]
        serializer_class=AnswerSerializer
        queryset=Submission.objects.all()

        # def perform_create(self, serializer):
        #     submission_id = self.kwargs.get('pk')
        #     submission = get_object_or_404(

        #                     Submission,id=submission_id)

        #     answer = Answer.objects.create(
        #          submission=submission,
        #                      # other required fields
        #                      )
        #     serializer.save(submission_id=submission_id)

    def perform_create(self, serializer):

        submission_id = self.kwargs.get('submission_id')
        question_id = self.kwargs.get('question_id')

        submission = get_object_or_404(
            Submission, id=submission_id
        )

        question = get_object_or_404(
            Question, id=question_id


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

    queryset=Answer.objects.all()

    
    # def perform_create(self, serializer):
    #     submission_id = self.kwargs.get('pk')
    #     submission = get_object_or_404(

    #                     Submission,id=submission_id)

    #     answer = Answer.objects.create(
    #          submission=submission,
    #                      # other required fields
    #                      )
    #     serializer.save(submission_id=submission_id)

    

    # def get_object(self):
    #     return Answer.objects.get()


