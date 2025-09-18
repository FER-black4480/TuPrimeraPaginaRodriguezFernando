from django import forms
from .models import Cliente, Producto, Receta

class ClienteForm(forms.ModelForm):
    class Meta:
        model = Cliente
        fields = '__all__'


class ProductoForm(forms.ModelForm):
    class Meta:
        model = Producto
        fields = '__all__'

class RecetaForm(forms.ModelForm):
    class Meta:
        model = Receta
        fields = '__all__'

class BusquedaProductoForm(forms.Form):
    consulta = forms.CharField(label="Buscar producto", max_length=100, required=False)
