from django.db import migrations

SEDES_USM = [
    "Casa Central (valparaíso)",
    "Campus Santiago San Joaquín",
    "Campus Santiago Vitacura",
    "Sede Viña del Mar",
    "Sede Concepción",
]

def poblar_sedes(apps, schema_editor):
    Campus = apps.get_model('reviews', 'Campus')
    for sede_nombre in SEDES_USM:
        Campus.objects.create(nombre=sede_nombre)

class Migration(migrations.Migration):

    dependencies = [
        ('reviews', '0001_initial'),
    ]

    operations = [
        migrations.RunPython(poblar_sedes),
    ]
