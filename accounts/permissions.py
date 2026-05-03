# accounts/permissions.py
from rest_framework.permissions import BasePermission

class IsAdmin(BasePermission):
    def has_permission(self, request, view):
        return request.user.role == 'admin'

class IsGestionnaire(BasePermission):
    def has_permission(self, request, view):
        return request.user.role in ['admin', 'gestionnaire']

class IsCoach(BasePermission):
    def has_permission(self, request, view):
        return request.user.role in ['admin', 'coach']

class IsMembre(BasePermission):
    def has_permission(self, request, view):
        return request.user.is_authenticated