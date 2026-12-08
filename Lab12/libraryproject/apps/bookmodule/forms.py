from django import forms
from .models import Address, Student, Student2
from .models import Photo

class StudentForm(forms.ModelForm):
    age = forms.IntegerField(min_value=1, max_value=120)

    address = forms.ModelChoiceField(
        queryset=Address.objects.order_by("city"),
        empty_label="Choose a city",
    )

    class Meta:
        model = Student
        fields = ["name", "age", "address"]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields["address"].label_from_instance = (
            lambda address: address.city
        )
class Student2Form(forms.ModelForm):
    age = forms.IntegerField(min_value=1, max_value=120)

    addresses = forms.ModelMultipleChoiceField(
        queryset=Address.objects.order_by("city"),
        widget=forms.CheckboxSelectMultiple,
    )

    class Meta:
        model = Student2
        fields = ["name", "age", "addresses"]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields["addresses"].label_from_instance = (
            lambda address: address.city
        )
class PhotoForm(forms.ModelForm):
    class Meta:
        model = Photo
        fields = ["title", "image"]