from django.shortcuts import render, redirect, get_object_or_404
from django.utils import timezone
from datetime import timedelta
from .models import Sala, Reservacion
from .forms import Form_Reservacion

def home(request):
    # Liberar salas cuyo tiempo expiró
    now = timezone.now()
    reservas = Reservacion.objects.all()

    for r in reservas:
        if r.hora_termino <= now:
            r.sala_reservada.disponible = True
            r.sala_reservada.save()

    salas = Sala.objects.filter(capacidad__lte=6)

    return render(request, "home.html", {"salas": salas})


def reservar(request, sala_id):
    sala = get_object_or_404(Sala, id=sala_id)

    if not sala.disponible:
        return render(request, "error.html", {"mensaje": "La sala no está disponible."})

    if request.method == "POST":
        form = Form_Reservacion(request.POST)
        if form.is_valid():
            reserva = form.save(commit=False)
            reserva.sala_reservada = sala
            reserva.hora_termino = timezone.now() + timedelta(hours=2)
            reserva.save()

            sala.disponible = False
            sala.save()

            return redirect("home")
    else:
        form = Form_Reservacion()

    return render(request, "reservar.html", {"form": form, "sala": sala})
