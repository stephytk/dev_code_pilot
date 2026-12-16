from rest_framework.permissions import BasePermission

class StudentOnly(BasePermission):

    def has_object_permission(self, request, view, obj):
        return request.user == obj.submission.student

class AdminOnly(BasePermission):

    def has_permission(self, request, view):
        return (
            request.user.is_authenticated
            and request.user.role == "admin"
        )