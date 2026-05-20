from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('core', '0003_hero_slider'),
    ]

    operations = [
        migrations.AddField(
            model_name='car',
            name='embed_url',
            field=models.URLField(blank=True, help_text='URL для iframe embed, например https://sketchfab.com/models/.../embed', verbose_name='Ссылка на Sketchfab'),
        ),
    ]
