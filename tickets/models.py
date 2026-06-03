from django.db import models
from django.contrib.auth.models import User

class Ticket(models.Model):
    
    # Categorías de equipos
    TIPO_EQUIPO = [
        ('PC', 'PC escritorio'),
        ('NB', 'Notebook'),
        ('IMP', 'Impresora'),
        ('RED', 'Red/Switch'),
        ('SRV', 'Servidor'),
        ('OTR', 'Otro'),
    ]

    CATEGORIA = [
        ('HARD', 'Hardware'),
        ('SOFT', 'Software/SO'),
        ('RED', 'Redes/Conectividad'),
        ('USR', 'Usuario/Permisos'),
        ('OTR', 'Otro'),
    ]

    ESTADO = [
        ('ABI', 'Abierto'),
        ('PRO', 'En Progreso'),
        ('CIE', 'Cerrado'),
        ('DER', 'Derivado'),
    ]

    PRIORIDAD = [
        ('B', 'Baja'),
        ('M', 'Media'),
        ('A', 'Alta'),
    ]
    UBUCACION = [
        ('OFI', 'Oficina'),
        ('LAB', 'Laboratorio'),
        ('REM', 'Remoto'),
        ('OTR', 'Otro'),
    ]

    # campos del usuario
    ubicacion = models.CharField(max_length=3, choices=UBUCACION)
    tipo_equipo = models.CharField(max_length=3, choices=TIPO_EQUIPO)
    categoria = models.CharField(max_length=4, choices=CATEGORIA)
    descripcion = models.TextField()
    
    # campos del técnico
    prioridad = models.CharField(max_length=1, choices=PRIORIDAD, default='M')
    sintomas = models.TextField(blank=True, null=True)
    diagnostico = models.TextField(blank=True, null=True)
    solucion = models.TextField(blank=True, null=True)
    estado = models.CharField(max_length=3, choices=ESTADO, default='ABI')
    tiempo_resolucion = models.CharField(max_length=50, blank=True, null=True)

    # campos automaticos
    usuario = models.ForeignKey(User, on_delete=models.CASCADE, related_name='tickets_abiertos')
    tecnico = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='tickets_asignados')
    fecha_apertura = models.DateTimeField(auto_now_add=True)
    fecha_actualizacion = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Ticket #{self.id} - {self.get_categoria_display()} - {self.get_estado_display()}"

    class Meta:
        ordering = ['-fecha_apertura']
# Create your models here.
