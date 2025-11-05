from django.forms import ModelForm, Form, TextInput, Textarea, Select, DateInput, FileInput, ChoiceField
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

class TaskFilterForm(Form):
    STATUS_CHOICES = [
        ("all", "ALL"),
        ("todo", "TO DO"),
        ("in_progress", "IN PROGRESS"),
        ("done", "DONE"),
        ]
    PRIORYTY_COICES = [
        ("all", "ALL"),
        ("low", "LOW"),
        ("medium", "MEDIUM"),
        ("high", "HIGH"),
    ]

    status = ChoiceField(choices=STATUS_CHOICES, required=False, label="Status", initial="all", widget=Select(attrs={"class": "form-control"}))
    priority = ChoiceField(choices=PRIORYTY_COICES, required=False, label="Priority", initial="all", widget=Select(attrs={"class": "form-control"}))

    