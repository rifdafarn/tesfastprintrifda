from django.urls import path
from . import views

urlpatterns = [
    path("", views.produk_list, name="produk_list"),
    path("tambah/", views.produk_create, name="produk_create"),
    path("edit/<int:pk>/", views.produk_edit, name="produk_edit"),

    # 🔥 TAMBAHKAN INI
    path("fetch/", views.fetch_produk, name="fetch_produk"),
]
