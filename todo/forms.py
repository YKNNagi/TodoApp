from django import forms
from .models import Todo

class TodoForm(forms.ModelForm):
    class Meta:
        model = Todo
        fields = ["title","priority"]

    def clean_priority(self):
        priority = self.cleaned_data["priority"]

        if priority not in ["高", "中", "低"]:
            raise forms.ValidationError(
                "優先度は「高・中・低」から入力してください。"
            )
        return priority