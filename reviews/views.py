from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Campus, Avisos

def register_view(request):
    if request.user.is_authenticated:
        return redirect('reviews:lista_avisos')

    if request.method == 'POST':
        nombre = request.POST.get('nombre')
        correo = request.POST.get('correo')
        contrasena = request.POST.get('contraseña')

        if User.objects.filter(username = correo).exists():
            messages.warning(request, 'Ese correo electrónico ya está registrado.')
            return redirect('reviews:register')

        user = User.objects.create_user(
            username=correo,
            email=correo,
            password=contrasena,
            first_name = nombre
        )

        messages.success(request, 'Registro exitoso. Ahora puedes iniciar sesión.')
        return redirect('reviews:login')

    return render(request, 'reviews/register.html')

def login_view(request):
    if request.user.is_authenticated:
        return redirect('reviews:lista_avisos')

    if request.method == 'POST':
        correo = request.POST.get('correo')
        contrasena = request.POST.get('contraseña')

        user = authenticate(request, username=correo, password=contrasena)

        if user is not None:
            login(request, user)
            messages.success(request, f'¡Bienvenido de vuelta, {user.first_name}!')
            return redirect('reviews:lista_avisos')
        else:
            messages.error(request, 'Correo electrónico o contraseña incorrectos.')
            return redirect('reviews:login')
    return render(request, 'reviews/login.html')

def logout_view(request):
    logout(request)
    messages.info(request, 'Has cerrado sesión exitosamente.')
    return redirect('reviews:login')

def lista_avisos(request):
    """ main page que muestra todos los avisos, muestra de la más reciente a la más antigua """

    #obtener avisos de la base de datos
    avisos = Avisos.objects.all().order_by('-fecha_creacion')

    #pasar avisos a la plantilla
    context = {
        'avisos': avisos
    }

    return render(request, 'reviews/lista_avisos.html', context)

@login_required
def crear_aviso(request):
    """ Mostrar formulario para crear un nuevo aviso """

    #obtener datos
    if request.method == 'POST':
        titulo = request.POST.get('titulo')
        contenido = request.POST.get('contenido')
        campus_id = request.POST.get('campus_id')

        ubicacion = request.POST.get('ubicacion')
        tipo_barrera = request.POST.get('tipo_barrera')

        imagen = request.FILES.get('imagen')

        campus = get_object_or_404(Campus, id=campus_id)

        #crear aviso
        Avisos.objects.create(
            titulo = titulo,
            contenido = contenido,
            autor = request.user,
            campus = campus,
            ubicacion = ubicacion,
            tipo_barrera = tipo_barrera,
            imagen = imagen
        )

        messages.success(request, 'Aviso creado exitosamente.')
        return redirect('reviews:lista_avisos')
    else:
        #obtener todos los campus de la base de datos
        campuses = Campus.objects.all()

        #pasar a plantilla para menu desplegable
        context = {
            'campuses': campuses,
            'tipos_barrera': Avisos.TIPO_BARRERA_CHOICES
        }
        return render(request, 'reviews/crear_aviso.html', context)