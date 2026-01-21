from django.db import models

# Create your models here.
class Deadline(models.Model):
    title = models.CharField(max_length=200)
    subject = models.CharField(max_length=100)
    due_date = models.DateTimeField()

    def __str__(self):
        return self.title

    @property
    def is_urgent(self):
        from django.utils import timezone
        now = timezone.now()
        # Urgent if due within the next 24 hours
        return self.due_date <= now + timezone.timedelta(days=1)

    @property
    def days_left(self):
        from django.utils import timezone
        now = timezone.now()
        delta = self.due_date - now
        
        if delta.days == 0:
            return "Due Today"
        elif delta.days == 1:
            return "1 day left"
        else:
            return f"{delta.days} days left"