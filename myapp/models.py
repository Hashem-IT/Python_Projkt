from django.db import models

# Create  models here.


# diese Feature linkt zu database in admin-seite
class Feature(models.Model):
    # id: int  # mit models  jetzt braucht kein id

    name = models.CharField(max_length=100)
    details = models.CharField(max_length=1000)
    is_true: bool
