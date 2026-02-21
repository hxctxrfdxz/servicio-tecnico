from django.shortcuts import render

# Create your views here.
def vista_principal(request):
    return render(request, 'core/index.html',{'titulo': 'Bienvenido a Compustock'})

def login_view(request):
    return render(request, 'usuarios/login.html',{'titulo': 'Iniciar Sesión'})

def perfil_view(request):
    return render(request, 'usuarios/inicio.html',{'titulo': 'Mi Perfil'})