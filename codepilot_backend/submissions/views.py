from django.shortcuts import render,get_object_or_404

# Create your views here.
from submissions.models import Submission

from assessments.models import Assessment





from submissions.serializers import SubmissionSerializer 

from rest_framework import authentication,permissions

from rest_framework.generics import CreateAPIView,ListAPIView,RetrieveAPIView

from submissions.permissions import OwnerOnly

from submissions.permissions import SubmissionAdminOnly

from rest_framework.response import Response

from submissions.serializers import update_total_marks

from rest_framework.views import APIView

from answer.models import Answer

from django.db.models import Sum




class SubmissionCreateView(CreateAPIView):

    serializer_class = SubmissionSerializer

    authentication_classes = [authentication.TokenAuthentication]

    permission_classes = [OwnerOnly]

    def perform_create(self, serializer):

        assessment_id = self.kwargs.get('pk')

        assessment = get_object_or_404(Assessment, id=assessment_id)

        serializer.save(
            student=self.request.user,
            assessment=assessment
        )


    

class SubmissionListView(ListAPIView):

    serializer_class=SubmissionSerializer

    queryset=Submission.objects.all()

    
    authentication_classes=[authentication.TokenAuthentication]
    
    permission_classes=[SubmissionAdminOnly]

   


class SubmissionRetrieveView(RetrieveAPIView):

    serializer_class = SubmissionSerializer

    queryset = Submission.objects.all()

    authentication_classes = [
        authentication.TokenAuthentication
    ]

    permission_classes = [SubmissionAdminOnly]

class SubmissionStatusView(RetrieveAPIView):

    authentication_classes=[authentication.TokenAuthentication]

    permission_classes=[OwnerOnly]

    def get(self,request,pk):

        try:
            submission=Submission.objects.get(id=pk,student=request.user)

            return Response({
                "submission_id": submission.pk,
                "status": submission.status
            })
        except Submission.DoesNotExist:
            return Response({
                 "message": "Assessment not submitted yet"
            })

class SubmissionFinalAssessmentView(CreateAPIView):
    serializer_class = SubmissionSerializer

    authentication_classes=[authentication.TokenAuthentication]
    permission_classes=[OwnerOnly]

    def post(self,request,pk):

        try:
            submission=Submission.objects.get(id=pk,student=request.user)

            submission.status="submitted"
            submission.save()

            return Response({
                "message": "Assessment submitted successfully",
                "status": submission.status

            })
        except Submission.DoesNotExist:
            return Response({
                "message": "Submission not found"
            })



# class SubmissionEvaluateView(RetrieveAPIView):

#         serializer_class = SubmissionSerializer

#         queryset = Submission.objects.all()

#         authentication_classes = [authentication.TokenAuthentication]
        
#         permission_classes = [SubmissionAdminOnly]


#         def post(self, request, pk):



#             try:
#                 submission = Submission.objects.get(id=pk)

#                 submission.feedback = request.data.get("feedback")

#                 # Calculate total awarded marks
#                 total_marks =update_total_marks(submission)

#                 # Keep submission status as submitted
#                 # submission.status = "submitted"

#                 # Update evaluation state
#                 submission.evaluation_state = "evaluated"

#                 submission.save()

#                 return Response({
#                     "message": "Assessment evaluated successfully",
#                     "submission_id": submission.pk,
#                     "total_marks": submission.total_marks,
#                     "feedback": submission.feedback,
#                     "status": submission.status,
#                     "evaluation_state": submission.evaluation_state
#                 })

#             except Submission.DoesNotExist:
#                 return Response({
#                     "message": "Submission not found"
#                 }, status=404)


class SubmissionEvaluateView(APIView):

    authentication_classes = [authentication.TokenAuthentication]
    permission_classes = [SubmissionAdminOnly]

    def post(self, request, pk):

        submission = get_object_or_404(
            Submission,
            id=pk
        )

        # Calculate total marks from Answer model
        total_marks = Answer.objects.filter(
            submission=submission
        ).aggregate(
            total=Sum('awarded_marks')
        )['total'] or 0

        # Save calculated marks
        submission.total_marks = total_marks

        # Save feedback
        submission.feedback = request.data.get("feedback", "")

        submission.evaluation_state = "evaluated"

        submission.save()

        return Response({

            "message": "Assessment evaluated successfully",

            "submission_id": submission.pk,

            "total_marks": submission.total_marks,

            "feedback": submission.feedback,

            "status": submission.status,

            "evaluation_state": submission.evaluation_state

        })
# class EvaluationretrieveView(RetrieveAPIView):
#     queryset=Submission.objects.all()
#     serializer_class=SubmissionSerializer
#     authentication_classes = [authentication.TokenAuthentication]
#     permission_classes = [IsOwner]


class EvaluationretrieveView(APIView):

    authentication_classes = [
        authentication.TokenAuthentication]

    permission_classes = [OwnerOnly]

    def get(self, request, pk):

        submission = get_object_or_404(
            Submission,
            id=pk,
            student=request.user
        )

        return Response({

            "total_marks": submission.total_marks,

            "feedback": submission.feedback

        })







