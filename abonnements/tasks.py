# abonnements/tasks.py — Relances automatiques par email avant expiration
from celery import shared_task
from django.core.mail import send_mail
from django.utils import timezone
from datetime import timedelta
from .models import Abonnement

@shared_task
def relancer_abonnements_expirant():
    """Envoie un email 7 jours avant expiration."""
    dans_7_jours = timezone.now().date() + timedelta(days=7)
    abonnements = Abonnement.objects.filter(date_fin=dans_7_jours, actif=True)
    for abo in abonnements:
        send_mail(
            subject='Votre abonnement FitManage expire bientôt',
            message=f'Bonjour {abo.membre.first_name}, votre abonnement expire le {abo.date_fin}.',
            from_email='noreply@fitmanage.ma',
            recipient_list=[abo.membre.email],
        )