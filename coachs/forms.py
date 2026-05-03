from django import forms
from .models import SeanceCoach
from accounts.models import CustomUser

class SeanceCoachForm(forms.ModelForm):
    class Meta:
        model = SeanceCoach
        fields = ['membre', 'date_heure', 'duree_minutes', 'description']
        widgets = {
            'membre': forms.Select(attrs={'class': 'form-input'}),
            'date_heure': forms.DateTimeInput(attrs={'class': 'form-input', 'type': 'datetime-local'}),
            'duree_minutes': forms.NumberInput(attrs={'class': 'form-input', 'placeholder': '60'}),
            'description': forms.Textarea(attrs={'class': 'form-input', 'rows': 3, 'placeholder': 'Objectif de la séance...'}),
        }

    def __init__(self, *args, **kwargs):
        coach_user = kwargs.pop('coach', None)
        super(SeanceCoachForm, self).__init__(*args, **kwargs)
        
        if coach_user:
            # Récupérer les élèves personnels du coach
            eleves_persos_ids = list(CustomUser.objects.filter(
                membre__coach=coach_user
            ).values_list('id', flat=True))
            
            # Récupérer les élèves inscrits à ses cours collectifs
            from cours.models import Reservation
            mes_eleves_ids = list(Reservation.objects.filter(
                cours__coach=coach_user
            ).values_list('membre_id', flat=True).distinct())
            
            tous_mes_eleves_ids = set(mes_eleves_ids + eleves_persos_ids)
            
            self.fields['membre'].queryset = CustomUser.objects.filter(id__in=tous_mes_eleves_ids)
            self.fields['membre'].empty_label = "Sélectionnez un élève"
