from django.db import migrations

class Migration(migrations.Migration):
    dependencies = [
        ('common', '0004_questionanswer'),
    ]

    operations = [
        migrations.DeleteModel(name='QuestionAnswer'),
    ]
