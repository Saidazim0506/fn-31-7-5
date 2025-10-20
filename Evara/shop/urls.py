from django.urls import path
from views import dashboard, login_user, detail, profile_user, shop_page, logout_user, register_view, add_to_card, search_products, get_cart_page, del_cart_item

urlpatterns = [
    path('', dashboard, name="dashboard"),
    path('detail/', detail, name="detail"),
    path('profile/', profile_user, name="profile"),
    path('shop/', shop_page, name="shop"),
    path('search/', search_products, name="search_product"),

    path('login', login_user, name="login_user"),
    path('logout', logout_user, name="logout_user"),

    path('register/', register_view, name="register_user"),
    path('card/add/<int:product_id>/', add_to_card, name="add_card"),
    path('cart', get_cart_page(), name="card_page"),
]