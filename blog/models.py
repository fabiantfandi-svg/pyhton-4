from django.db import models
from django.contrib.auth.models import User
class Etiqueta(models.Model):
    """
    Modelo para etiquetas/tags
    """
    nombre = models.CharField(max_length=50, unique=True)
    color = models.CharField(max_length=7, default='#007bff')

    def __str__(self):
        return self.nombre

    class Meta:
        verbose_name = "Etiqueta"
        verbose_name_plural = "Etiquetas"

class Perfil(models.Model):
    """
    Extensión del modelo User (relación uno-a-uno)
    """
    usuario = models.OneToOneField(User, on_delete=models.CASCADE)
    biografia = models.TextField(max_length=500, blank=True)
    ubicacion = models.CharField(max_length=30, blank=True)
    fecha_nacimiento = models.DateField(null=True, blank=True)
    sitio_web = models.URLField(blank=True)
    avatar = models.ImageField(upload_to='avatars/', blank=True)

    def __str__(self):
        return f"Perfil de {self.usuario.username}"

class Post(models.Model):
    """
    Modelo Post actualizado con más relaciones
    """
    titulo = models.CharField(max_length=200)
    slug = models.SlugField(unique=True)
    autor = models.ForeignKey(User, on_delete=models.CASCADE, related_name='posts')
    categoria = models.ForeignKey('Categoria', on_delete=models.SET_NULL, null=True)
    etiquetas = models.ManyToManyField(Etiqueta, blank=True, related_name='posts')

    contenido = models.TextField()
    publicado = models.BooleanField(default=False)
    destacado = models.BooleanField(default=False)

    
    creado = models.DateTimeField(auto_now_add=True)
    actualizado = models.DateTimeField(auto_now=True)

    meta_descripcion = models.CharField(max_length=160, blank=True)
    meta_keywords = models.CharField(max_length=255, blank=True)

    def __str__(self):
        return self.titulo

    class Meta:
        ordering = ['-creado']
        verbose_name = "Post"
        verbose_name_plural = "Posts"



class Comentario(models.Model):
    """
    Sistema de comentarios con soporte para respuestas (hilos)
    """
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name='comentarios')
    autor = models.ForeignKey(User, on_delete=models.CASCADE)
    contenido = models.TextField()
    creado = models.DateTimeField(auto_now_add=True)
    activo = models.BooleanField(default=True)

    padre = models.ForeignKey(
        'self',
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name='respuestas'
    )

    def __str__(self):
        return f'Comentario de {self.autor.username} en {self.post.titulo}'

    class Meta:
        ordering = ['creado']
