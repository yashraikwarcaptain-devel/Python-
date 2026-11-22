import json
from django.shortcuts import render
from django.http import JsonResponse
# Create your views here.
def index(request):
    return render(request,"calculator.html")
def calculate(request):
    if request.method == "POST":
        data = json.loads(request.body)
        num1 = float(data.get("num1", 0))
        num2 = float(data.get("num2", 0))
        op = data.get("op")

        # Replace this block with your own Python calculator function if you have one
        if op == "+":
            result = num1 + num2
        elif op == "-":
            result = num1 - num2
        elif op == "*":
            result = num1 * num2
        elif op == "/":
            result = "Error: Division by zero" if num2 == 0 else num1 / num2
        else:
            result = "Invalid operator"

        return JsonResponse({"result": result})

    return JsonResponse({"error": "POST request required"}, status=400)