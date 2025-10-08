from django.forms import ModelForm, TextInput, Textarea, Select, DateInput
from tasks.models import Task


class TaskForm(ModelForm):
    class Meta:
        model = Task
        fields = ['name', 'description', 'status', 'prioryty', 'due_date']

        
        widgets = {
            "name": TextInput(attrs={"class": "form-control", "placeholder": "Назва задачі", "required":True }),
            "descriptiomn": Textarea(attrs={"class": "form-control", "placeholder": "Опис задачі", "required":True }),
            "status": Select(attrs={"class": "form-select", "required":True }),
            "prioryty": Select(attrs={"class": "form-select", "required":True }),
            "due_date": DateInput(attrs={"class": "form-control", "required":False, "type":"date" }),
        }