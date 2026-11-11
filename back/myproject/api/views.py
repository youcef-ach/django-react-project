from django.shortcuts import render
from django.contrib.auth.models import User
from rest_framework import generics
from .serializers import userSerializer, noteSerializer
from rest_framework.permissions import AllowAny, IsAuthenticated
from .models import Note
from rest_framework.response import Response


from rest_framework import status, generics

class createUserView(generics.CreateAPIView):
    serializer_class = userSerializer
    queryset = User.objects.all()
    permission_classes = [AllowAny]

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        user = serializer.save()
        return Response({"message": "User created successfully", "username": user.username}, status=status.HTTP_201_CREATED)


class createNoteView(generics.ListCreateAPIView):
    serializer_class = noteSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        return Note.objects.filter(author=user)

    def perform_create(self, serializer):
        if serializer.is_valid:
            serializer.save(author=self.request.user)
        else:
            print(serializer.errors)


class deleteNoteView(generics.DestroyAPIView):
    serializer_class = noteSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        return Note.objects.filter(author=user)
