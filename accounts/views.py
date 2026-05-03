from django.shortcuts import render
from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth import authenticate
from .models import CustomUser
from .serializers import UserSerializer, LoginSerializer

class UserViewSet(viewsets.ModelViewSet):
    queryset = CustomUser.objects.all()
    serializer_class = UserSerializer

    @action(detail=False, methods=['post'], permission_classes=[AllowAny])
    def login(self, request):
        serializer = LoginSerializer(data=request.data)
        if serializer.is_valid():
            user = authenticate(
                username=serializer.validated_data['username'],
                password=serializer.validated_data['password']
            )
            if user:
                refresh = RefreshToken.for_user(user)
                return Response({
                    'refresh': str(refresh),
                    'access': str(refresh.access_token),
                    'user': UserSerializer(user).data
                })
            return Response({'error': 'Invalid credentials'}, status=status.HTTP_401_UNAUTHORIZED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    @action(detail=False, methods=['post'], permission_classes=[IsAuthenticated])
    def logout(self, request):
        try:
            refresh_token = request.data["refresh_token"]
            token = RefreshToken(refresh_token)
            token.blacklist()
            return Response({'message': 'Successfully logged out'})
        except Exception as e:
            return Response({'error': str(e)}, status=status.HTTP_400_BAD_REQUEST)

from django.contrib.auth import login, logout
from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import CustomUserCreationForm, CustomAuthenticationForm

from django.db import IntegrityError

def register_view(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            try:
                user = form.save()
                # Créer le profil Membre par défaut (inactif)
                from membres.models import Membre
                if user.role == 'membre':
                    Membre.objects.get_or_create(user=user, abonnement_actif=False)
                
                login(request, user, backend='django.contrib.auth.backends.ModelBackend')
                messages.success(request, f"Compte créé avec succès ! Bienvenue, {user.username}.")
                return redirect('home')
            except IntegrityError:
                form.add_error('username', "Ce nom d'utilisateur est déjà pris.")
        else:
            messages.error(request, "Veuillez corriger les erreurs ci-dessous.")

    else:
        form = CustomUserCreationForm()
    return render(request, 'accounts/register.html', {'form': form})

def login_view(request):
    if request.user.is_authenticated:
        return redirect('home')
        
    if request.method == 'POST':
        form = CustomAuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            messages.success(request, f"Connexion réussie ! Bienvenue, {user.username}.")
            # Redirection selon le rôle
            if user.role == 'coach':
                return redirect('espace_coach')
            elif user.role == 'membre':
                return redirect('espace_membre')
            elif user.role in ('admin', 'gestionnaire') or user.is_superuser:
                return redirect('custom_dashboard')
            return redirect('home')
        else:
            messages.error(request, "Nom d'utilisateur/email ou mot de passe incorrect.")
    else:
        form = CustomAuthenticationForm()
    return render(request, 'accounts/login.html', {'form': form})

def logout_view(request):
    logout(request)
    messages.success(request, "Vous avez été déconnecté avec succès.")
    return redirect('home')

from django.contrib.auth.decorators import user_passes_test
from django.contrib.auth import get_user_model

def is_admin(user):
    return user.is_authenticated and (user.role == 'admin' or user.is_superuser)

@user_passes_test(is_admin, login_url='login')
def custom_dashboard(request):
    User = get_user_model()
    users = User.objects.select_related('membre').all()
    stats = {
        'total_users': users.count(),
        'admins': users.filter(role='admin').count(),
        'membres': users.filter(role='membre').count(),
        'coachs': users.filter(role='coach').count(),
    }
    return render(request, 'accounts/admin_dashboard.html', {'users': users, 'stats': stats})

from django.shortcuts import get_object_or_404

@user_passes_test(is_admin, login_url='login')
def toggle_user_status(request, user_id):
    User = get_user_model()
    target_user = get_object_or_404(User, id=user_id)
    if target_user != request.user:  # Empêcher de se désactiver soi-même
        target_user.is_active = not target_user.is_active
        target_user.save()
        messages.success(request, f"Le statut de {target_user.username} a été mis à jour.")
    else:
        messages.error(request, "Vous ne pouvez pas désactiver votre propre compte.")
    return redirect('custom_dashboard')

@user_passes_test(is_admin, login_url='login')
def delete_user(request, user_id):
    User = get_user_model()
    target_user = get_object_or_404(User, id=user_id)
    if target_user != request.user:
        target_user.delete()
        messages.success(request, f"L'utilisateur {target_user.username} a été supprimé.")
    else:
        messages.error(request, "Vous ne pouvez pas supprimer votre propre compte.")
    return redirect('custom_dashboard')

@user_passes_test(is_admin, login_url='login')
def add_coach(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            try:
                user = form.save(commit=False)
                user.role = 'coach'  # Forcer le rôle à "coach"
                user.save()
                messages.success(request, f"Le coach {user.username} a été ajouté avec succès.")
                return redirect('custom_dashboard')
            except IntegrityError:
                form.add_error('username', "Ce nom d'utilisateur est déjà pris.")
        else:
            messages.error(request, "Veuillez corriger les erreurs ci-dessous.")
    else:
        form = CustomUserCreationForm()
    return render(request, 'accounts/add_coach.html', {'form': form})
