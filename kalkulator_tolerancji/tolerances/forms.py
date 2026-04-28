from django import forms

TYPE_CHOICES = [
    ("shaft", "Wałek"),
    ("hole", "Otwór"),
]

DEVIATION_CHOICES = [
    ("h", "h"), ("g", "g"), ("f", "f"),
    ("e", "e"), ("d", "d"),
    ("H", "H"),
]

IT_CHOICES = [
    ("5", "IT5"), ("6", "IT6"), ("7", "IT7"),
    ("8", "IT8"), ("9", "IT9"), ("10", "IT10"),
]

class ToleranceForm(forms.Form):
    nominal = forms.FloatField(
        label="Średnica nominalna (mm)",
        min_value=1,
        max_value=500,
        widget=forms.NumberInput(attrs={"step": "0.001"})
    )

    type_choice = forms.ChoiceField(
        label="Typ elementu",
        choices=TYPE_CHOICES
    )

    deviation = forms.ChoiceField(
        label="Odchyłka",
        choices=DEVIATION_CHOICES
    )

    it_grade = forms.ChoiceField(
        label="Pole tolerancji",
        choices=IT_CHOICES
    )
    