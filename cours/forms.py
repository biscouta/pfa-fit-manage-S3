from django import forms
from .models import CoursCollectif
from accounts.models import CustomUser

class CoursCollectifForm(forms.ModelForm):
    class Meta:
        model = CoursCollectif
        fields = ['titre', 'coach', 'date_heure', 'duree_minutes', 'capacite_max']
        widgets = {
            'titre': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'Ex: Yoga du Matin'}),
            'coach': forms.Select(attrs={'class': 'form-input'}),
            'date_heure': forms.DateTimeInput(attrs={'class': 'form-input', 'type': 'datetime-local'}),
            'duree_minutes': forms.NumberInput(attrs={'class': 'form-input', 'placeholder': '60'}),
            'capacite_max': forms.NumberInput(attrs={'class': 'form-input', 'placeholder': '20'}),
        }

    def __init__(self, *args, **kwargs):
        user = kwargs.pop('user', None)
        super(CoursCollectifForm, self).__init__(*args, **kwargs)
        
        # Restrict coach choices to users with role 'coach'
        self.fields['coach'].queryset = CustomUser.objects.filter(role='coach')
        
        if user and user.role == 'coach':
            # Hide the coach field for coaches, it will be set automatically
            self.fields['coach'].widget = forms.HiddenInput()
            self.fields['coach'].required = False
