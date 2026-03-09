from django.shortcuts import render, redirect
from .models import Auto
from .forms import AutoForm

def lista_autos(request):
    autos = Auto.objects.all()
    return render(request, 'autos/lista.html', {'autos': autos})

def agregar_auto(request):
    if request.method == 'POST':
        form = AutoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('lista_autos')
    else:
        form = AutoForm()
    return render(request, 'autos/formulario.html', {'form': form})