from django.conf import settings
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
import google.generativeai as genai

def _get_model():
    api_key = settings.GEMINI_API_KEY
    if not api_key:
        raise RuntimeError("GEMINI_API_KEY is missing. Add it to your .env file.")
    genai.configure(api_key=api_key)
    # A fast, cost-effective text model for prototyping; adjust if needed.
    return genai.GenerativeModel("gemini-1.5-flash")

@api_view(["GET", "POST"])
@permission_classes([AllowAny])
def generate_text(request):
    prompt = request.data.get("prompt") if request.method == "POST" else request.GET.get("prompt")
    if not prompt:
        return Response({"error": 'Provide a "prompt" as JSON or query string.'}, status=400)

    try:
        model = _get_model()
        resp = model.generate_content(prompt)
        text = getattr(resp, "text", "") or ""
        return Response({"output": text})
    except Exception as e:
        return Response({"error": str(e)}, status=500)
