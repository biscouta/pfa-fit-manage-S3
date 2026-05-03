from django.contrib.auth.backends import ModelBackend
from django.contrib.auth import get_user_model
from django.db.models import Q

class EmailOrUsernameModelBackend(ModelBackend):
    def authenticate(self, request, username=None, password=None, **kwargs):
        UserModel = get_user_model()
        try:
            # Fetch user by email or username
            user = UserModel.objects.filter(Q(username=username) | Q(email=username)).first()
        except UserModel.DoesNotExist:
            return None
            
        if user and user.check_password(password):
            return user
        return None
