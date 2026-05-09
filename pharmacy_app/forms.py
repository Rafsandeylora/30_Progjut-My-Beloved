from django import forms


class PrescriptionItemForm(forms.Form):
    """Form item resep.

    `itemId` di-generate otomatis saat save — tidak ditampilkan ke user
    supaya dokter tidak perlu hafal kode obat internal.
    Label semua field ditulis title-case agar tidak muncul uppercase
    (CSS .mc-form label memakai text-transform:uppercase yang sudah cukup
    memberikan visual hierarchy; kita cukup pakai kata biasa di sini).
    """

    medicineName = forms.CharField(
        max_length=200,
        label="Nama Obat",
        widget=forms.TextInput(attrs={"placeholder": "contoh: Paracetamol"}),
    )
    dosage = forms.CharField(
        max_length=100,
        label="Dosis",
        widget=forms.TextInput(attrs={"placeholder": "contoh: 500mg"}),
    )
    quantity = forms.IntegerField(
        min_value=1,
        label="Jumlah",
        widget=forms.NumberInput(attrs={"placeholder": "contoh: 10"}),
    )
    instruction = forms.CharField(
        max_length=1000,
        label="Aturan Pakai",
        widget=forms.TextInput(attrs={"placeholder": "contoh: 3x sehari setelah makan"}),
    )

    def clean_medicineName(self):
        value = self.cleaned_data["medicineName"].strip()
        if not value:
            raise forms.ValidationError("Nama obat wajib diisi.")
        return value

    def clean_dosage(self):
        value = self.cleaned_data["dosage"].strip()
        if not value:
            raise forms.ValidationError("Dosis wajib diisi.")
        return value

    def clean_instruction(self):
        return self.cleaned_data["instruction"].strip()
