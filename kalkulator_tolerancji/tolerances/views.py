from django.shortcuts import render
from .forms import ToleranceForm
from .calculators import calculate

def home(request):
    form = ToleranceForm(request.POST or None)
    min_dim = None
    max_dim = None

    if form.is_valid():
        nominal = float(form.cleaned_data["nominal"])
        deviation = form.cleaned_data["deviation"]
        it_grade = form.cleaned_data["it_grade"]
        type_choice = form.cleaned_data["type_choice"]

        result = calculate(nominal, deviation, it_grade, type_choice)

        if result:
            min_dim, max_dim = result

    return render(request, "calculator.html", {
        "form": form,
        "min_dim": min_dim,
        "max_dim": max_dim,
    })

