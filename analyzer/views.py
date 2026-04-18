import random
from django.shortcuts import render


# Create your views here.
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import AllowAny, IsAuthenticated
import json
from django.http import JsonResponse
from .models import Analysis
from .gemini_ai import analyze_legal_text


class DemoAnalyzeView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        return Response({'success': True, 'message': 'Demo working!'})


class AnalyzeTextView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        text = request.data.get("text")
        folder_id = request.data.get("folder_id")

        folder = None
        if folder_id:
            try:
                folder = Folder.objects.get(id=folder_id, user=request.user)
            except Folder.DoesNotExist:
                return Response({"error": "Invalid folder"}, status=400)

        # 👉 AI call
        result = analyze_legal_text(text)

        try:
            data = json.loads(result)
        except BaseException:
            return Response({"error": "AI response invalid"}, status=400)

        # 👉 SAVE
        Analysis.objects.create(
            user=request.user,
            folder=folder,
            filename="Manual Input",
            summary=data.get("summary"),
            risk_level=data.get("risk_level"),
            risk_score=data.get("risk_score"),
            result_json=data
        )

        return Response({
            "success": True,
            "data": data
        })


class HistoryView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        return Response({'success': True, 'data': []})


class FolderView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        return Response({'success': True, 'data': []})

    def post(self, request):
        return Response({'success': True, 'message': 'Folder created!'})


class SignupView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        return Response({'success': True, 'message': 'Signup working!'})


class LoginView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        return Response({'success': True, 'message': 'Login working!'})


class ProfileView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        return Response({'success': True, 'data': 'Profile data'})


class LogoutView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        return Response({'success': True, 'message': 'Logout working!'})


class SendOTPView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        mobile = request.data.get('mobile')
        otp = "123456"

        print(f"OTP for {mobile} is {otp}")

        return Response({
            'success': True,
            'message': 'OTP sent',
            'otp': otp
        })


class VerifyOTPView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        otp = request.data.get('otp')

        if otp == "123456":
            return Response({
                'success': True,
                'message': 'OTP verified'
            })
        else:
            return Response({
                'success': False,
                'message': 'Invalid OTP'
            })


class DeleteAnalysisView(APIView):
    permission_classes = [IsAuthenticated]

    def delete(self, request, id):
        try:
            analysis = Analysis.objects.get(id=id, user=request.user)
            analysis.delete()

            return Response({
                "success": True,
                "message": "Deleted successfully"
            })

        except Analysis.DoesNotExist:
            return Response({
                "success": False,
                "message": "Data not found"
            }, status=404)

    def upload_and_analyze(request):
        if request.method == "POST":
            file = request.FILES.get("file")

        if not file:
            return JsonResponse({"error": "No file uploaded"})

        content = file.read().decode("utf-8")

        result = analyze_legal_text(content)

        try:
            data = json.loads(result)
        except BaseException:
            return JsonResponse({"error": "AI response invalid"})

        Analysis.objects.create(
            user=request.user,
            filename=file.name,
            summary=data.get("summary"),
            risk_level=data.get("risk_level"),
            risk_score=data.get("risk_score"),
            result_json=data
        )

        return JsonResponse({"msg": "Saved", "data": data})
