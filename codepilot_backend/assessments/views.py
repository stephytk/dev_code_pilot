from django.shortcuts import render

# Create your views here.

from assessments.models import Assessment

from assessments.serializers import AssessmentSerializer

from rest_framework.generics import ListCreateAPIView,RetrieveUpdateDestroyAPIView,CreateAPIView

from rest_framework import authentication,permissions

from assessments.permissions import AdminOnly

from rest_framework.response import Response



class AssessmentListCreateView(ListCreateAPIView):
    authentication_classes=[authentication.TokenAuthentication]
    permission_classes=[permissions.IsAuthenticated]

    serializer_class=AssessmentSerializer

    queryset=Assessment.objects.all() 

    def get_queryset(self):
        return Assessment.objects.filter(creator=self.request.user)

    def perform_create(self, serializer):
        return serializer.save(creator=self.request.user)

    # def get_queryset(self):
    #     return Assessment.objects.filter(creator=self.request.user)

    # def perform_create(self, serializer):
    #     return serializer.save(creator=self.request.user)

class AssessmentRetrieveUpdateDeleteView(RetrieveUpdateDestroyAPIView):
    authentication_classes=[authentication.TokenAuthentication]
    permission_classes=[AdminOnly]
    
    serializer_class=AssessmentSerializer

    queryset=Assessment.objects.all()


class AssessmentPublishView(CreateAPIView):
    authentication_classes=[authentication.TokenAuthentication]
    permission_classes=[AdminOnly]

    serializer_class=AssessmentSerializer
    queryset=Assessment.objects.all()

    def post(self,request,pk):
        try:
            assessment=Assessment.objects.get(id=pk)

            assessment.status=True

            assessment.save()

            return Response({
                "message":"Assessment published successfully",
                "status": assessment.status
            })
        except Assessment.DoesNotExist:

            return Response({
                "error":"Assessment not found"
            })