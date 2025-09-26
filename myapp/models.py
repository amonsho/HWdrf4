from django.db import models

class Studend(models.Model):
    full_name = models.CharField(max_length=100)
    email = models.EmailField()
    is_deleted = models.BooleanField(default=False)

    def delete(self):
        self.is_deleted = True
        self.save(update_fields=['is_deleted'])

    def restore(self):
        self.is_deleted = False
        self.save(update_fields=['is_deleted'])

    def save(self, *args, **kwargs):
        self.full_name = self.full_name.capitalize()
        super().save(*args, **kwargs)

    def __str__(self):
        return self.full_name
        


class Course(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    is_deleted = models.BooleanField(default=False)

    def delete(self):
        self.is_deleted=True
        self.save(update_fields=['is_deleted'])

    def restore(self):
        self.is_deleted=False
        self.save(update_fields=['is_deleted'])

    def save(self, *args, **kwargs):
        self.name = self.name.capitalize()
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name

