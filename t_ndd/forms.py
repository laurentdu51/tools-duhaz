from django import forms

class T_NDD_Dom(forms.Form):
	dom = forms.CharField(label='Le nom de domaine', max_length=128)
class T_NDD_Record(forms.Form):
	dom = forms.CharField(label='Enregistrement à tester', max_length=128)
