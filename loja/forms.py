from django import forms

from .models import Pedido


class PedidoForm(forms.ModelForm):
    class Meta:
        model = Pedido
        fields = ["nome_cliente", "telefone", "tipo_entrega", "endereco", "horario", "observacoes"]
        widgets = {
            "tipo_entrega": forms.RadioSelect,
            "horario": forms.TimeInput(attrs={"type": "time"}),
            "observacoes": forms.Textarea(attrs={"rows": 3, "placeholder": "Ex.: pão bem moreninho, sem cebola..."}),
            "telefone": forms.TextInput(attrs={"placeholder": "(61) 90000-0000"}),
        }

    def clean(self):
        dados = super().clean()
        if dados.get("tipo_entrega") == Pedido.ENTREGA and not dados.get("endereco"):
            self.add_error("endereco", "Informe o endereço para a entrega.")
        return dados


class AcompanharForm(forms.Form):
    codigo = forms.CharField(
        label="Código do pedido",
        max_length=6,
        widget=forms.TextInput(attrs={"placeholder": "Ex.: A1B2C3", "autocomplete": "off"}),
    )

    def clean_codigo(self):
        return self.cleaned_data["codigo"].strip().upper()
