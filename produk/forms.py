from django import forms
from .models import Produk, Kategori, Status


class ProdukForm(forms.ModelForm):
    class Meta:
        model = Produk
        fields = ["nama_produk", "harga", "kategori", "status"]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        # pastikan dropdown selalu baca data terbaru
        self.fields["kategori"].queryset = Kategori.objects.all()
        self.fields["status"].queryset = Status.objects.all()

        self.fields["kategori"].empty_label = "-- Pilih Kategori --"
        self.fields["status"].empty_label = "-- Pilih Status --"

    def clean_nama_produk(self):
        nama = self.cleaned_data.get("nama_produk")
        if not nama:
            raise forms.ValidationError("Nama produk wajib diisi")
        return nama

    def clean_harga(self):
        harga = self.cleaned_data.get("harga")
        if harga is None:
            raise forms.ValidationError("Harga wajib diisi")
        if harga < 0:
            raise forms.ValidationError("Harga harus angka positif")
        return harga
