from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.shortcuts import render, redirect
from shop.models import Product, Category
from shop.forms import RegisterForm
from .card import Cart
# Create your views here.

def dashboard(request):
    categories = Category.objects.all()
    cart = Cart(request)
    context = {
        "categories": categories,
        "cart_count": cart.get_count
    }
    return render(request, "shop/index.html", context=context)

def detail(request):
    data = {
        "path": "Haqida"
    }
    return render(request, "shop/detail.html", context=data)

@login_required()
def profile_user(request):
    return render(request, "shop/account.html")


def shop_page(request):
    products = Product.objects.all()
    q = request.GET.get('q')
    if q:
        products = Product.objects.filter(Q(name__icontain=q) | Q(description__icontain=q))
    paginator = Paginator(products, 8)
    cart = Cart(request)

    page = request.GET.get("page")

    page_product = paginator.get_page("page")

    data = {
        "page": "Maxsulotlar",
        "products": page_product,
        "cart_count": cart.get_count(),
        "count": products.count()
    }

    return render(request, "shop/shop.html", context=data)



