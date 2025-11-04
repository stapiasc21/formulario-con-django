from django.shortcuts import render
from .forms import EstudianteForm

def registrar_estudiante(request):
    if request.method == 'POST':
        form = EstudianteForm(request.POST)
        if form.is_valid():
            form.save()
            return render(request, 'exito.html')
    else:
        form = EstudianteForm()
    return render(request, 'formulario.html', {'form': form})
