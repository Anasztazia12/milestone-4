from datetime import time, timedelta

from django import forms
from django.utils import timezone

from .models import Order


class OrderForm(forms.ModelForm):

    class Meta:
        model = Order
        fields = ['full_name', 'email', 'phone_number', 'collection_time']
        widgets = {
            'collection_time': forms.DateTimeInput(
                attrs={'type': 'datetime-local'},
                format='%Y-%m-%dT%H:%M',
            ),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['phone_number'].required = True
        self.fields['collection_time'].required = True
        for field in self.fields.values():
            field.widget.attrs['class'] = 'form-control'
        earliest = timezone.localtime() + timedelta(hours=1)
        self.fields['collection_time'].widget.attrs['min'] = (
            earliest.strftime('%Y-%m-%dT%H:%M')
        )

    def clean_collection_time(self):
        now = timezone.localtime()
        collection_time = self.cleaned_data['collection_time']
        collection_time = timezone.localtime(collection_time)
        closing = time(21)
        if collection_time.weekday() in [4, 5]:
            closing = time(23)
        last_order = time(closing.hour - 1)

        if now.time() < time(11, 30) or now.time() > last_order:
            raise forms.ValidationError(
                'Sorry, we are not taking orders right now.'
            )
        if collection_time.date() != now.date():
            raise forms.ValidationError(
                'You can only order for today.'
            )
        if collection_time < now + timedelta(hours=1):
            raise forms.ValidationError(
                'Your food takes one hour to prepare.'
            )
        if collection_time.time() > closing:
            raise forms.ValidationError(
                'Please choose a time before we close.'
            )
        return collection_time
