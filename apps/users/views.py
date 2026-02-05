from django.shortcuts import render
from rest_framework import generics
from rest_framework.response import Response
from rest_framework.permissions import AllowAny, IsAuthenticated
from django.core.mail import send_mail
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework.views import APIView
# local
from .serializers import UserProfileSerializers, LoginSerializser
from .models import UserProfile
from .permissions import IsAdmin, IsMentor, IsStudent
from .utilis import generate_otp, otp_is_valid

class RegisterApiView(generics.CreateAPIView):
  serializer_class = UserProfileSerializers
  permission_classes = [AllowAny]
  def post(self, request, *args, **kwargs):
      serializer = self.serializer_class(data=request.data)
      if serializer.is_valid():
        email = serializer.validated_data['email']
        if UserProfile.objects.filter(email=email).exists():
          return Response({'error': 'User with this email already exist'}, status=400)
        user = UserProfile.objects.create_user(
          username=serializer.validated_data['username'],
          email=email,
          password=serializer.validated_data['password'],
          role=serializer.validated_data['role'],
          is_active=False
        )
        otp = generate_otp(user)

        send_mail(''
        'Your Registration OTP Code',
        f'Your OTP code is {otp}',
        'ismatismoilov709@gmail.com',
        [email],
        fail_silently=False
      )
        return Response({'message': 'OTP send your email please varify it'}, status=200)
      return Response(serializer.errors, status=400)

class LoginApiView(generics.CreateAPIView):
   serializer_class = LoginSerializser
   permission_classes = [AllowAny]

   def post(self, request, *args, **kwargs):
      email = request.data.get('email')
      otp_code = request.data.get('otp_code')

      try:
         user = UserProfile.objects.get(email=email, otp_code=otp_code)
         if not otp_is_valid:
            return Response({'message': 'OTP is expired'}, status=400)
         user.is_active = True
         user.otp_code = None
         user.otp_created_at = None
         user.save()
         refresh = RefreshToken.for_user(user)
         return Response({'message': 'Account verfied', 'access': str(refresh.access_token), 'refresh': str(refresh)})
      except UserProfile.DoesNotExist:
         return Response({'error': 'Invalid email or OTP'}, status=400)

class LogoutView(APIView):
    permission_classes = (IsAuthenticated,)
    def post(self, request):
        try:
            refresh_token = request.data["refresh_token"]
            token = RefreshToken(refresh_token)
            token.blacklist()
            return Response(status=205)
        except Exception as e:
            return Response(status=400, data={'error': str(e)})