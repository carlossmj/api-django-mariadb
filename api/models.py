# This is an auto-generated Django model module.
# You'll have to do the following manually to clean this up:
#   * Rearrange models' order
#   * Make sure each model has one field with primary_key=True
#   * Make sure each ForeignKey and OneToOneField has `on_delete` set to the desired behavior
#   * Remove `managed = False` lines if you wish to allow Django to create, modify, and delete the table
# Feel free to rename the models, but don't rename db_table values or field names.
from django.db import models


class UmqAparato(models.Model):
    apa_id = models.AutoField(primary_key=True, db_comment='Id')
    apa_nombre = models.CharField(max_length=255, db_comment='Nombre')
    apa_cantidad = models.IntegerField(db_comment='Cantidad')
    apa_fkmodelo = models.ForeignKey('UmqModelo', models.DO_NOTHING, db_column='apa_fkmodelo', db_comment='Modelo')
    apa_potenciawatt = models.DecimalField(db_column='apa_potenciaWatt', max_digits=12, decimal_places=2, db_comment='PotenciaWatt')  # Field name made lowercase.
    apa_voltaje = models.DecimalField(max_digits=12, decimal_places=2, db_comment='Voltaje')
    apa_fktipoaparato = models.ForeignKey('UmqTipoAparato', models.DO_NOTHING, db_column='apa_fktipoAparato', db_comment='TipoAparato')  # Field name made lowercase.
    apa_fkubicacion = models.ForeignKey('UmqUbicacion', models.DO_NOTHING, db_column='apa_fkubicacion', db_comment='Ubicacion')
    apa_fkestado = models.ForeignKey('UmqEstado', models.DO_NOTHING, db_column='apa_fkestado', db_comment='Estado')

    class Meta:
        managed = False
        db_table = 'umq_aparato'


class UmqConsumo(models.Model):
    con_id = models.AutoField(primary_key=True, db_comment='Id')
    con_cantidadhorauso = models.IntegerField(db_column='con_cantidadHoraUso', db_comment='CantidadHoraUso')  # Field name made lowercase.
    con_fkfrecuencia = models.ForeignKey('UmqFrecuencia', models.DO_NOTHING, db_column='con_fkfrecuencia', db_comment='Frecuencia')
    con_motivo = models.CharField(max_length=255, db_comment='Motivo')
    con_fkdiauso = models.ForeignKey('UmqDiaUso', models.DO_NOTHING, db_column='con_fkdiaUso', db_comment='DiaUso')  # Field name made lowercase.
    con_fkaparato = models.ForeignKey(UmqAparato, models.DO_NOTHING, db_column='con_fkaparato', db_comment='Aparato')

    class Meta:
        managed = False
        db_table = 'umq_consumo'


class UmqCosto(models.Model):
    cos_id = models.AutoField(primary_key=True, db_comment='Id')
    cos_preciokwh = models.DecimalField(db_column='cos_precioKwh', max_digits=12, decimal_places=2, db_comment='PrecioKwh')  # Field name made lowercase.
    cos_fkdivisa = models.ForeignKey('UmqDivisa', models.DO_NOTHING, db_column='cos_fkdivisa', db_comment='Divisa')
    cos_fkconsumo = models.ForeignKey(UmqConsumo, models.DO_NOTHING, db_column='cos_fkconsumo', db_comment='Consumo')
    cos_consumokwh = models.DecimalField(db_column='cos_consumoKwh', max_digits=12, decimal_places=2, db_comment='ConsumoKwh')  # Field name made lowercase.
    cos_total = models.DecimalField(max_digits=12, decimal_places=2, db_comment='Total')
    cos_fecha = models.DateField(db_comment='Fecha')
    cos_fkgasto = models.ForeignKey('UmqPresupuesto', models.DO_NOTHING, db_column='cos_fkgasto', db_comment='Gasto')

    class Meta:
        managed = False
        db_table = 'umq_costo'


class UmqDiaUso(models.Model):
    diauso_id = models.AutoField(primary_key=True, db_comment='Id')
    diauso_nombre = models.CharField(max_length=255, db_comment='Nombre')

    class Meta:
        managed = False
        db_table = 'umq_dia_uso'


class UmqDivisa(models.Model):
    div_id = models.AutoField(primary_key=True, db_comment='Id')
    div_nombre = models.CharField(max_length=255, db_comment='Nombre')

    class Meta:
        managed = False
        db_table = 'umq_divisa'


class UmqEstado(models.Model):
    est_id = models.AutoField(primary_key=True, db_comment='Id')
    est_nombre = models.CharField(max_length=255, db_comment='Nombre')

    class Meta:
        managed = False
        db_table = 'umq_estado'


class UmqFrecuencia(models.Model):
    fre_id = models.AutoField(primary_key=True, db_comment='Id')
    fre_nombre = models.CharField(max_length=255, db_comment='Nombre')

    class Meta:
        managed = False
        db_table = 'umq_frecuencia'


class UmqMarca(models.Model):
    mar_id = models.AutoField(primary_key=True, db_comment='Id')
    mar_nombre = models.CharField(max_length=255, db_comment='Nombre')

    class Meta:
        managed = False
        db_table = 'umq_marca'


class UmqModelo(models.Model):
    mod_id = models.AutoField(primary_key=True, db_comment='Id')
    mod_nombre = models.CharField(max_length=255, db_comment='Nombre')
    mod_fkmarca = models.ForeignKey(UmqMarca, models.DO_NOTHING, db_column='mod_fkmarca', db_comment='Marca')

    class Meta:
        managed = False
        db_table = 'umq_modelo'


class UmqPresupuesto(models.Model):
    gas_id = models.AutoField(primary_key=True, db_comment='Id')
    gas_nombre = models.CharField(max_length=255, db_comment='Nombre')
    gas_presupuesto = models.DecimalField(max_digits=12, decimal_places=2, db_comment='Presupuesto')
    gas_gastoactual = models.DecimalField(db_column='gas_gastoActual', max_digits=12, decimal_places=2, db_comment='GastoActual')  # Field name made lowercase.
    gas_gastomaximo = models.DecimalField(db_column='gas_gastoMaximo', max_digits=12, decimal_places=2, db_comment='GastoMaximo')  # Field name made lowercase.
    gas_fechainicio = models.DateField(db_column='gas_fechaInicio', db_comment='FechaInicio')  # Field name made lowercase.
    gas_fechafin = models.DateField(db_column='gas_fechaFin', db_comment='FechaFin')  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'umq_presupuesto'


class UmqTipoAparato(models.Model):
    tipapa_id = models.AutoField(primary_key=True, db_comment='Id')
    tipapa_nombre = models.CharField(max_length=255, db_comment='Nombre')

    class Meta:
        managed = False
        db_table = 'umq_tipo_aparato'


class UmqUbicacion(models.Model):
    ubi_id = models.AutoField(primary_key=True, db_comment='Id')
    ubi_nombre = models.CharField(max_length=255, db_comment='Nombre')

    class Meta:
        managed = False
        db_table = 'umq_ubicacion'
