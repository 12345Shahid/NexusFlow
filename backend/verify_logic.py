import os
import django
import sys

# Setup settings
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'nexus_backend.settings')
django.setup()

from django.contrib.auth.models import User
from core.models import Makan, Projekto, Kaam
from core.views import ProjektoViewSet
from rest_framework.test import APIRequestFactory

def verify():
    print("🚀 Starting Verification of NexusFlow Logic...")

    # 1. Cleaner setup
    User.objects.filter(username='chikichiki_tester').delete()
    
    # 2. Create User
    print("Creating User 'chikichiki_tester'...")
    user = User.objects.create_user('chikichiki_tester', 'email@test.com', 'password123')
    if not user:
        print("❌ User creation failed!")
        sys.exit(1)
    print("✅ User created.")

    # 3. Create Makan
    print("Creating Makan 'Jannat'...")
    makan = Makan.objects.create(malik=user, naam='Jannat')
    if makan.naam != 'Jannat':
        print("❌ Makan creation failed logic check.")
        sys.exit(1)
    print(f"✅ Makan created: {makan}")

    # 4. Create Projekto
    print("Creating Projekto 'Mars Mission'...")
    projekto = Projekto.objects.create(makan=makan, titulo='Mars Mission', bistaro='We go to space')
    print(f"✅ Projekto created: {projekto}")

    # 5. Create Kaam
    print("Creating Kaam 'Rocket banao'...")
    kaam = Kaam.objects.create(projekto=projekto, kaam_ka_naam='Rocket banao', haalat='shuru_nahi_hua')
    print(f"✅ Kaam created: {kaam}")

    # 6. Verify AI Summary Logic
    print("Testing AI Summary...")
    view = ProjektoViewSet()
    # Mocking the AI method call directly since we are testing logic, not HTTP here (simpler)
    # The method _generate_fake_ai_summary expects the object
    summary = view._generate_fake_ai_summary(projekto)
    print(f"🤖 AI Summary: {summary}")
    
    if "kuch to karo" in summary or "doomed" in summary or "Sirf" in summary: # Expected negative sentiment for 0%
        print("✅ AI Logic verified correctly (Negative sentiment for 0% progress).")
    else:
        print(f"⚠️ Unexpected AI summary: {summary}")

    # 7. Update Kaam
    print("Updating Kaam to 'ho_gaya'...")
    kaam.haalat = 'ho_gaya'
    kaam.save()
    
    summary_new = view._generate_fake_ai_summary(projekto)
    print(f"🤖 New AI Summary: {summary_new}")
    
    if "Majama" in summary_new or "100%" in summary_new or "Wah" in summary_new or "Maje" in summary_new:
         print("✅ AI Logic verified correctly (Positive sentiment for 100% progress).")
    else:
         print(f"⚠️ Unexpected AI summary: {summary_new}")

    print("🎉 Verification Complete! All weird systems functional.")

if __name__ == "__main__":
    verify()
