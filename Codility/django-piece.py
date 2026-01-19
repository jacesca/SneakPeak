"""Get function in django"""
import json

from django.db import models
from django.http import HttpRequest
from django.http import HttpResponse
from django.http import JsonResponse


class Product(models.Model):
    name = models.CharField(max_length=15, primary_key=True)
    price = models.IntegerField()
    quantity = models.IntegerField()


def shopping(request: HttpRequest) -> HttpResponse:
    if request.method == 'POST':
        return HttpResponse(status=405)
    if request.method == 'GET':
        # Implement your solution here
        budget = request.GET.get('budget')

        products = Product.objects.all().order_by('price')
        
        try: 
            budget = int(budget)
        except Exception as e:
            return HttpResponse(status=404)

        wallet = budget
        result = {}
        for item in products:
            if wallet >= item.price:
                quantity = wallet // item.price
                if quantity > 0:
                    if quantity > item.quantity:
                        quantity = item.quantity
                    result[item.name] = quantity
                    wallet -= quantity*item.price

        return JsonResponse(result)
