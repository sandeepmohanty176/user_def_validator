from django import forms

def check_for_s(value):
    if value.lower()[0]=='s':
        raise forms.ValidationError('name start with s')
    


class ContactFrom(forms.Form):
    name=forms.CharField(validators=[check_for_s])
    age=forms.IntegerField()
    email=forms.EmailField()
    reenterEmail=forms.EmailField()
    botcatcher=forms.CharField(widget=forms.HiddenInput,required=False)

    def clean(self):
        e=self.cleaned_data['email']
        re=self.cleaned_data['reenterEmail']
        if e!=re:
            raise forms.ValidationError('Email not match')

    def clean_botcatcher(self):
        bot=self.cleaned_data['botcatcher']
        if len(bot)>0:
            raise forms.ValidationError('invalid')


