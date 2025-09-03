from django.contrib import admin
from .models import SearchRooms
from django import forms

class ChoseRoom(forms.ModelForm):
    class Meta:
        model=SearchRooms
        fields=['rent','rooms_count','water_fesility',]
    def clean(self):
        cleaned_data=super().clean()
        rent=cleaned_data.get('rent')
        rooms_count=cleaned_data.get('rooms_count')
        water_fesility=cleaned_data.get('water_fesility')
        if not (rent<10000 and rooms_count>2 and water_fesility == 'unlimited'):
            raise forms.ValidationError('we want room which have rent below 10000,rooms above 2 and water fesility unlimited')
        return cleaned_data
class ChoseRoomadmin(admin.ModelAdmin):
    form=ChoseRoom
admin.site.register(SearchRooms,ChoseRoomadmin)