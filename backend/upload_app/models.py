
from django.db import models

class Profile(models.Model):
    name = models.CharField(max_length=100)
    bio = models.TextField(blank=True)
    
    # 👇 YAHAN JADU HAI
    # upload_to='profiles/': Matlab media folder ke andar 'profiles' naam ka folder banao wahan rakho
    picture = models.ImageField(upload_to='profiles/', blank=True, null=True)

    def __str__(self):
        return self.name