from django.forms import ModelForm, TextInput, Textarea, Select, DateInput, FileInput
from tasks.models import Task, Comment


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

class CommentForm(ModelForm):
    class Meta:
        model = Comment
        fields = ['content', 'media']
        widgets = {
            "content": Textarea(attrs={"class": "form-control", "placeholder": "Add a comment...", "required":True }),
            "media": FileInput(),
        }