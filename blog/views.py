from django.shortcuts import render
from django.http import HttpResponse
def inicio(request):
    """
    Vista simple que devuelve un mensaje de bienvenida
    request: objeto que contiene información de la petición HTTP
    """
    return HttpResponse("¡Bienvenido a mi blog!")
def saludo(request, nombre):
    """
    Vista con parámetro dinámico
    nombre: parámetro que viene de la URL
    """
    mensaje = f"¡Hola, {nombre}! Bienvenido a mi blog."
    return HttpResponse(mensaje)