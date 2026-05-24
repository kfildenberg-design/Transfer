from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('core', '0005_landscapeimage'),
    ]

    operations = [
        migrations.AddField(
            model_name='bookingrequest',
            name='date',
            field=models.DateField(blank=True, null=True, verbose_name='Дата'),
        ),
        migrations.AddField(
            model_name='bookingrequest',
            name='time',
            field=models.TimeField(blank=True, null=True, verbose_name='Время'),
        ),
    ]
