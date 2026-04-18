from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework import status
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth import authenticate, get_user_model
from .serializers import SignupSerializer, UserProfileSerializer

User = get_user_model()


# 🔐 SIGNUP
class SignupView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        serializer = SignupSerializer(data=request.data)
        if serializer.is_valid():
            user = serializer.save()

            refresh = RefreshToken.for_user(user)

            return Response({
                'success': True,
                'message': 'Account created successfully!',
                'token': str(refresh.access_token),
                'refresh': str(refresh),
                'user': {
                    'name': user.get_full_name(),
                    'email': user.email,
                    'docs_used': user.docs_used,
                    'docs_limit': user.docs_limit,
                }
            }, status=status.HTTP_201_CREATED)

        return Response({
            'success': False,
            'errors': serializer.errors
        }, status=status.HTTP_400_BAD_REQUEST)


# 🔐 LOGIN (EMAIL BASED FIXED)
class LoginView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        email = request.data.get('email', '')
        password = request.data.get('password', '')

        user_obj = User.objects.filter(email=email).first()

        if user_obj:
            user = authenticate(username=user_obj.username, password=password)
        else:
            user = None

        if user:
            refresh = RefreshToken.for_user(user)

            return Response({
                'success': True,
                'token': str(refresh.access_token),
                'refresh': str(refresh),
                'user': {
                    'name': user.get_full_name(),
                    'email': user.email,
                    'docs_used': user.docs_used,
                    'docs_limit': user.docs_limit,
                }
            })

        return Response({
            'success': False,
            'message': 'Invalid email or password'
        }, status=status.HTTP_401_UNAUTHORIZED)


# 👤 PROFILE (PROTECTED)
class ProfileView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        serializer = UserProfileSerializer(request.user)
        return Response({
            'success': True,
            'data': serializer.data
        })

    def put(self, request):
        serializer = UserProfileSerializer(
            request.user,
            data=request.data,
            partial=True
        )
        if serializer.is_valid():
            serializer.save()
            return Response({
                'success': True,
                'data': serializer.data
            })
        return Response(serializer.errors, status=400)


# 🚪 LOGOUT
class LogoutView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        return Response({
            'success': True,
            'message': 'Logged out successfully'
        })
    
# 📲 SEND OTP
class SendOTPView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        mobile = request.data.get('mobile')

        if not mobile:
            return Response({
                'success': False,
                'message': 'Mobile number required'
            }, status=400)

        otp = "123456"  # Dummy OTP

        print(f"OTP for {mobile} is {otp}")

        return Response({
            'success': True,
            'message': 'OTP sent successfully'
        })


# ✅ VERIFY OTP + AUTO SIGNUP
class VerifyOTPView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        otp = request.data.get('otp')
        email = request.data.get('email')
        password = request.data.get('password')

        if otp != "123456":
            return Response({
                'success': False,
                'message': 'Invalid OTP'
            }, status=400)

        # 🔥 OTP correct → signup/login
        user_obj = User.objects.filter(email=email).first()

        if user_obj:
            user = user_obj  # already exists → login
        else:
            user = User.objects.create_user(
                username=email,
                email=email,
                password=password
            )

        refresh = RefreshToken.for_user(user)

        return Response({
            'success': True,
            'message': 'OTP verified & login successful',
            'token': str(refresh.access_token),
            'refresh': str(refresh),
        })