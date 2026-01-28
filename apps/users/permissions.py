from rest_framework import permissions

class IsAdmin(permissions.BasePermission):
  def has_permission(self, request, view):
    if request.user.is_authenticated and request.user.role == "admin":
      return True
    return False

class IsStudent(permissions.BasePermission):
  def has_permission(self, request, view):
    if request.user.is_authenticated and request.user.role == 'student':
      return True
    return False

class IsMentor(permissions.BasePermission):
  def has_permission(self, request, view):
    if request.user.is_authenticated and request.user.role == 'teacher':
      return True
    return False