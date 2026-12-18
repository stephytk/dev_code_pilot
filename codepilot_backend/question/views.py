from django.shortcuts import render,get_object_or_404
from question.models import Question

# Create your views here.
from question.serializers import QuestionSerializers
from rest_framework.generics import ListCreateAPIView,RetrieveUpdateDestroyAPIView
from rest_framework import authentication,permissions
from assessments.models import Assessment


from question.permissions import AdminOnly

class QuestionListCreateView(ListCreateAPIView):

    authentication_classes = [authentication.TokenAuthentication]
    permission_classes =[AdminOnly]

    serializer_class = QuestionSerializers

    def get_queryset(self):
        return Question.objects.filter(
            assessment_id=self.kwargs['pk'],
            assessment__creator=self.request.user
        )

    def perform_create(self, serializer):

        assessment = get_object_or_404(
            Assessment,
            id=self.kwargs['pk'],
            creator=self.request.user
        )

          # Get the last question of this assessment
        last_question = Question.objects.filter(
            assessment=assessment
        ).order_by('-display_order').first()

        # Start numbering from 1
        if last_question:
            next_order = last_question.display_order + 1
        else:
            next_order = 1

        serializer.save(
            assessment=assessment,
            display_order=next_order
        )


class QuestionRetrieveUpdateDeleteView(RetrieveUpdateDestroyAPIView):

    authentication_classes = [authentication.TokenAuthentication]
    permission_classes = [AdminOnly]

    serializer_class = QuestionSerializers

    def get_queryset(self):
        return Question.objects.filter(
            assessment__creator=self.request.user
        )

    # queryset = Question.objects.all()
   

    