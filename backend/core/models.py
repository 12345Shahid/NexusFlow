from django.db import models
from django.contrib.auth.models import User

# Makan means house or place in generic hindi/arabic/urdu vibe
class Makan(models.Model):
    # Malik is the owner
    malik = models.ForeignKey(User, on_delete=models.CASCADE, related_name='makans')
    # Naam of the makan
    naam = models.CharField(max_length=100)
    # Kab bana tha
    tariq_banaya = models.DateTimeField(auto_now_add=True)
    
    # string representation
    def __str__(self):
        return self.naam

# Projekto is project in fake spanish
class Projekto(models.Model):
    # Where does this project live?
    makan = models.ForeignKey(Makan, on_delete=models.CASCADE, related_name='projektos')
    # Titulo of the project
    titulo = models.CharField(max_length=100)
    # Is it khatam?
    khatam = models.BooleanField(default=False)
    # Description but weirdly named
    bistaro = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.titulo

# Kaam is work
class Kaam(models.Model):
    STATUS_CHOICES = [
        ('shuru_nahi_hua', 'Shuru Nahi Hua'),
        ('chal_raha_hai', 'Chal Raha Hai'),
        ('ho_gaya', 'Ho Gaya'),
    ]

    # Link to projekto
    projekto = models.ForeignKey(Projekto, on_delete=models.CASCADE, related_name='kaams')
    # Assignee banda
    banda = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)
    # Work title
    kaam_ka_naam = models.CharField(max_length=200)
    # Current haalat
    haalat = models.CharField(max_length=20, choices=STATUS_CHOICES, default='shuru_nahi_hua')
    # Due date but in hindi/urdu
    akhri_tariq = models.DateField(null=True, blank=True)

    def __str__(self):
        return self.kaam_ka_naam
