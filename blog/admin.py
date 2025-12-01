from django.contrib import admin
from .models import Categoria, Post
@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    """
    Configuración personalizada del admin para Post
    """

    list_display = ('titulo', 'autor', 'categoria', 'publicado', 'creado')

    list_filter = ('publicado', 'categoria', 'creado', 'autor')

    search_fields = ('titulo', 'contenido')

    list_editable = ('publicado',)

    readonly_fields = ('creado', 'actualizado')

    fieldsets = (
        ('Información básica', {
            'fields': ('titulo', 'slug', 'autor', 'categoria')
        }),
        ('Contenido', {
            'fields': ('contenido', 'publicado')
        }),
        ('Fechas', {
            'fields': ('creado', 'actualizado'),
            'classes': ('collapse',),
        }),
    )

    prepopulated_fields = {'slug': ('titulo',)}

    date_hierarchy = 'creado'

    ordering = ('-creado',)

    list_per_page = 20



@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'descripcion', 'creado', 'contar_posts')
    search_fields = ('nombre', 'descripcion')
    ordering = ('nombre',)

    def contar_posts(self, obj):
        """
        Método personalizado para mostrar cantidad de posts asociados
        """
        return obj.post_set.count()

    contar_posts.short_description = 'Número de posts'
