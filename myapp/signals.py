from django.db.models.signals import post_save,pre_save
from django.dispatch import receiver
from .models import Studend, Course



@receiver(pre_save, sender=Studend)
def zhournal_student_data(sender, instance, **kwargs):
    with open('zournal_student.txt','a') as f:
        f.write(f"Создан новый студент: {instance.full_name}\n")


@receiver(post_save, sender=Course)
def zhournal_course_data(sender, instance, **kwargs):
    with open('zournal_course.txt','a') as f:
        f.write(f"Добавлен новый курс: {instance.name}\n")