import json
from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .logic import run_calculator, run_converter, run_scientific


def index(request):
    return render(request, 'index.html')

def help(request):
    return render(request, 'help.html')

def about(request):
    return render(request, 'about.html')

def credits(request):
    return render(request, 'credits.html')

def scientific(request):
    return render(request, 'scientific.html')

def converter(request):
    return render(request, 'converter.html')

@csrf_exempt
def calculate(request):
    if request.method == "POST":
        data = json.loads(request.body)
        result = run_calculator(data.get("num1", 0), data.get("num2", 0), data.get("op"))
        return JsonResponse({"result": result})
    return JsonResponse({"error": "POST required"}, status=400)

@csrf_exempt
def convert_api(request):
    if request.method == "POST":
        data = json.loads(request.body)
        result = run_converter(
            data.get("category"),
            data.get("value"),
            data.get("from_unit"),
            data.get("to_unit"),
        )
        return JsonResponse({"result": result})
    return JsonResponse({"error": "POST required"}, status=400)

@csrf_exempt
def scientific_api(request):
    if request.method == "POST":
        data = json.loads(request.body)
        result = run_scientific(
            data.get("expression", ""),
            data.get("angle_mode", "DEG")
        )
        return JsonResponse({"result": result})
    return JsonResponse({"error": "POST required"}, status=400)