from django.db import migrations, models
import django.db.models.deletion

class Migration(migrations.Migration):
    initial = True
    dependencies = []
    operations = [
        migrations.CreateModel(
            name='Livro',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('titulo', models.CharField(max_length=150)),
                    ('autor', models.CharField(max_length=100)),
                    ('genero', models.CharField(choices=[('FICCAO', 'Ficção'), ('TECNICO', 'Técnico'), ('DIDATICO', 'Didático')], max_length=8)),
                    ('ano_publicacao', models.IntegerField()),
            ],
        ),
    ]
