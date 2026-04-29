from django import forms
from crispy_forms.helper import FormHelper
from crispy_forms.layout import Submit, Layout, Row, Column, Field
from .models import Task

class TaskForm(forms.ModelForm):
    class Meta:
        model = Task
        fields = ['title', 'description', 'category', 'priority', 'status', 'due_date']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter task title'}),
            'description': forms.Textarea(attrs={'rows': 3, 'placeholder': 'Task description (optional)'}),
            'due_date': forms.DateTimeInput(attrs={'type': 'datetime-local'}),
            'priority': forms.Select(attrs={'class': 'form-select'}),
            'status': forms.Select(attrs={'class': 'form-select'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.helper = FormHelper()
        self.helper.form_method = 'post'
        self.helper.label_class = 'form-label'
        self.helper.field_class = 'form-control mb-3'
        self.helper.layout = Layout(
            Field('title', css_class='form-control-lg'),
            'description',
            Row(
                Column('category', css_class='col-md-6'),
                Column('priority', css_class='col-md-6'),
                css_class='form-row mb-3'
            ),
            Row(
                Column('status', css_class='col-md-6'),
                Column('due_date', css_class='col-md-6'),
                css_class='form-row'
            ),
            Submit('submit', 'Save Task', css_class='btn btn-primary btn-lg w-100')
        )