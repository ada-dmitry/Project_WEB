import django.db.models.deletion
from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('cleaning', '0002_services'),
    ]

    operations = [
        migrations.CreateModel(
            name='Order',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('date', models.DateField(verbose_name='Дата')),
                ('start_time', models.TimeField(verbose_name='Время начала')),
                ('end_time', models.TimeField(verbose_name='Время окончания')),
                ('client', models.ForeignKey(
                    on_delete=django.db.models.deletion.CASCADE,
                    to='cleaning.client',
                    verbose_name='Клиент',
                )),
                ('brigade', models.ForeignKey(
                    on_delete=django.db.models.deletion.CASCADE,
                    to='cleaning.brigade',
                    verbose_name='Бригада',
                )),
            ],
            options={
                'verbose_name': 'Заказ',
                'verbose_name_plural': 'Заказы',
                'ordering': ['date'],
            },
        ),
    ]
