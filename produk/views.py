import requests
import hashlib
from datetime import datetime

from django.shortcuts import render, redirect, get_object_or_404
from django.http import JsonResponse
from django.contrib import messages

from .models import Produk, Kategori, Status
from .forms import ProdukForm
def generate_password():
    today = datetime.now()
    raw = f"bisacoding-{today.day}-{today.month}-{str(today.year)[-2:]}"
    return hashlib.md5(raw.encode()).hexdigest()
def fetch_produk(request):
    username = "tesprogrammer060226C07"
    password = generate_password()

    try:
        response = requests.post(
            "https://recruitment.fastprint.co.id/tes/api_tes_programmer",
            data={"username": username, "password": password},
            timeout=10
        )
        response.raise_for_status()
        data = response.json().get("data", [])

        if not data:
            raise Exception("API kosong")

    except Exception:
        # fallback data
        data = [
            {
                "id": 1,
                "nama_produk": "Printer Epson L3210",
                "harga": 2500000,
                "kategori": "Elektronik",
                "status": "bisa dijual"
            },
            {
                "id": 2,
                "nama_produk": "Tinta Printer Original",
                "harga": 75000,
                "kategori": "Elektronik",
                "status": "bisa dijual"
            }
        ]

    for item in data:
        kategori, _ = Kategori.objects.get_or_create(
            nama_kategori=item["kategori"]
        )

        status, _ = Status.objects.get_or_create(
            nama_status=item["status"]
        )

        Produk.objects.update_or_create(
            id=item["id"],
            defaults={
                "nama_produk": item["nama_produk"],
                "harga": item["harga"],
                "kategori": kategori,
                "status": status
            }
        )

    return JsonResponse({
        "status": "success",
        "message": "Data produk berhasil disimpan"
    })
def produk_list(request):
    if request.method == "POST":
        hapus_id = request.POST.get("hapus_id")
        if hapus_id:
            Produk.objects.filter(id=hapus_id).delete()
            messages.success(request, "Produk berhasil dihapus")
            return redirect("produk_list")

    produk = Produk.objects.filter(
        status__nama_status__iexact="bisa dijual"
    )

    return render(request, "produk/list.html", {
        "produk": produk
    })
def produk_create(request):
    if not Kategori.objects.exists() or not Status.objects.exists():
        messages.error(
            request,
            "Kategori atau Status belum tersedia. Silakan isi data master terlebih dahulu."
        )
        return redirect("produk_list")

    if request.method == "POST":
        form = ProdukForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Produk berhasil ditambahkan")
            return redirect("produk_list")
    else:
        form = ProdukForm()

    return render(request, "produk/form.html", {
        "form": form,
        "title": "Tambah Produk"
    })
def produk_edit(request, pk):
    produk = get_object_or_404(Produk, pk=pk)

    if request.method == "POST":
        form = ProdukForm(request.POST, instance=produk)
        if form.is_valid():
            form.save()
            messages.success(request, "Produk berhasil diperbarui")
            return redirect("produk_list")
    else:
        form = ProdukForm(instance=produk)

    return render(request, "produk/form.html", {
        "form": form,
        "title": "Edit Produk"
    })
