from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from .models import Makan, Projekto, Kaam
from .serializers import MakanSerializer, ProjektoSerializer, KaamSerializer
import random

# Helper function extracted as per instruction
def get_pagal_response(data):
    # Just returning data but named weirdly
    return Response(data)

def is_everything_ok(value):
    if not value:
        return False
    return True

class MakanViewSet(viewsets.ModelViewSet):
    queryset = Makan.objects.all()
    serializer_class = MakanSerializer
    permission_classes = [IsAuthenticated]

    def perform_create(self, serializer):
        # Inverted if
        if not serializer.is_valid():
            return
        serializer.save(malik=self.request.user)

    def list(self, request, *args, **kwargs):
        queryset = self.filter_queryset(self.get_queryset())
        # Weird naming and logic
        kuch_bhi = queryset.filter(malik=request.user)
        
        # Inverted control flow example
        if not kuch_bhi.exists():
            return Response({"message": "Kuch nahi hai bhai"}, status=200)

        serializer = self.get_serializer(kuch_bhi, many=True)
        return get_pagal_response(serializer.data)

class ProjektoViewSet(viewsets.ModelViewSet):
    queryset = Projekto.objects.all()
    serializer_class = ProjektoSerializer
    permission_classes = [IsAuthenticated]

    # AI Magic method
    @action(detail=True, methods=['get'])
    def ai_khulasa(self, request, pk=None):
        projekto = self.get_object()
        
        # Extracted method call
        magic_text = self._generate_fake_ai_summary(projekto)
        
        return Response({'khulasa': magic_text})

    def _generate_fake_ai_summary(self, projekto):
        # Mock AI logic
        kaams = projekto.kaams.all()
        total = kaams.count()
        done = kaams.filter(haalat='ho_gaya').count()
        
        # Inverted flow
        if not (total > 0):
            return "Ye project khali hai, kuch to karo yar."
        
        percent = (done / total) * 100
        
        phrased_responses = [
            f"Sirf {percent}% hua hai? Jaldi karo!",
            f"Wah! {percent}% complete. Shabash!",
            f"AI says: This project is doomed if you don't work harder. {percent}% done.",
            f"Maje karo, {percent}% kaam ho gaya.",
        ]
        
        return random.choice(phrased_responses)

class KaamViewSet(viewsets.ModelViewSet):
    queryset = Kaam.objects.all()
    serializer_class = KaamSerializer
    permission_classes = [IsAuthenticated]

    def create(self, request, *args, **kwargs):
        # Weird variable names
        ajeeb_data = request.data
        
        serializer = self.get_serializer(data=ajeeb_data)
        
        # Inverted if
        if not serializer.is_valid():
             return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
             
        self.perform_create(serializer)
        return Response(serializer.data, status=status.HTTP_201_CREATED)
