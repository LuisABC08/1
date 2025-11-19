from django.db import models

# ==========================================
# MODELO: PROVEEDOR (Equivalente a Categoría en tu guía)
# ==========================================
class Proveedor(models.Model):
    id_proveedor = models.AutoField(primary_key=True) # Django lo crea auto, pero podemos especificar
    nombre = models.CharField(max_length=100)
    contacto = models.CharField(max_length=100)
    telefono = models.CharField(max_length=20)
    email = models.EmailField(max_length=100)
    direccion = models.CharField(max_length=255)
    activo = models.BooleanField(default=True)
    fecha_registro = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.nombre

# ==========================================
# MODELO: CLIENTES (Pendiente para después)
# ==========================================
class Cliente(models.Model):
    nombre = models.CharField(max_length=100)
    apellido = models.CharField(max_length=100)
    email = models.EmailField(max_length=100)
    telefono = models.CharField(max_length=20)
    fecha_registro = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"{self.nombre} {self.apellido}"

# ==========================================
# MODELO: VIDEOJUEGO (Equivalente a Película)
# ==========================================
class Videojuego(models.Model):
    titulo = models.CharField(max_length=150)
    genero = models.CharField(max_length=50)
    plataforma = models.CharField(max_length=50)
    precio = models.DecimalField(max_digits=10, decimal_places=2)
    fecha_lanzamiento = models.DateField()
    desarrollador = models.CharField(max_length=100)
    
    # Relación con Proveedor (Un videojuego tiene un proveedor, un proveedor muchos videojuegos)
    proveedor = models.ForeignKey(Proveedor, on_delete=models.CASCADE, related_name="videojuegos")
    
    def __str__(self):
        return self.titulo