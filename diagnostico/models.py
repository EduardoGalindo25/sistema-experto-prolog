from django.db import models

class ConsultaDiagnostico(models.Model):
    fecha = models.DateTimeField(auto_now_add=True)
    sintomas_detectados = models.TextField()  # Guardaremos los IDs separados por comas
    falla_id = models.CharField(max_length=100)
    falla_nombre = models.CharField(max_length=200)
    explicacion = models.TextField()
    solucion = models.TextField()

    def __str__(self):
        return f"Diagnostico {self.falla_nombre} - {self.fecha.strftime('%d/%m/%Y')}"

    class Meta:
        verbose_name = "Consulta de Diagnóstico"
        verbose_name_plural = "Consultas de Diagnóstico"
        ordering = ['-fecha']
