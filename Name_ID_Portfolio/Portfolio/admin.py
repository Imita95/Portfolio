from django.contrib import admin
from .models import User, Skill, Project, Experience, Education, Contact

admin.site.register(User)
admin.site.register(Skill)
admin.site.register(Project)
admin.site.register(Experience)
admin.site.register(Education)
admin.site.register(Contact)
