from django.urls import path
from answer.views import AnswerCreateView,AnswerListView,AnswerUpdateView

urlpatterns=[
    path("submission/<int:submission_id>/questions/<int:question_id>/solution/",AnswerCreateView.as_view()),
    path("submission/<int:pk>/questions/",AnswerListView.as_view()),
    path("submission/solution/<int:pk>/",AnswerUpdateView.as_view()),
    
]