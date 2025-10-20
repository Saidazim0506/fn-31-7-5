import json
from itertools import product

from django.shortcuts import render, redirect
from starlette.responses import JSONResponse
from shop.models import Product

class Cart:
    def __init__(self, request):
        self.session = request.session

        cart = self.session.get("session_key")

        if not cart:
            cart = self.session['session_key']={}

        self.cart = cart

    def get_count(self):
        return len(self.cart.keys())


    def get_products(self):
        products = []

        for pid in self.cart.items():
            product = {
                "quantity": quantity,
                "product": Product.objects.get(id=pid)
            }
            products.append(product)

        return products


    def add(self, product_id):
        product_id = str(product_id)

        if product_id in self.cart:
            self.cart[product_id]+=1
        else:
            self.cart[product_id] = 1

        self.session.modified = True


        def remove(self, product_id):
            if str(product_id) in self.cart.keys():
                del self.cart[str(product_id)]
                self.session.modified = True
                return True


        def get_count(self):
            return len(self.cart.key())




def add_to_card(request, product_id):
    cart = Cart(request)

    if Product.objects.filter(id=product_id).exists():
        cart.add(product_id)

    return JsonResponse({"message": "Savatga qoshildi", "cart_count": cart.get_count()})

def get_cart_page(request):
    cart = Cart(request)
    products = cart.get_products()

    data = {
        "path": "Savatcha",
        "cart_count": cart.get_count(),
        "products": products
    }

    return render(request, "shop/cart.html", context=data)

def del_cart_item(request, product_id):
    cart = Cart(request)

    if cart.remove(product_id):
        return redirect("card_page")
    products = cart.get_products()

    data = {
        "path": "Savatcha",
        "cart_count": cart.get_count(),
        "products": products
    }

    return render(request, "shop/cart.html", context=data)