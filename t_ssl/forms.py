from django import forms
#from django.forms.fields import CallableChoiceIterator

class T_SSL_decode_CRT(forms.Form):
	decode = forms.CharField(widget=forms.Textarea, label='Le CRT')

class T_SSL_decode_CSR(forms.Form):
	decode = forms.CharField(widget=forms.Textarea, label='Le CSR')

class T_SSL_gen_KEY_CSR(forms.Form):
	fqdn = forms.CharField(label='FQDN', max_length=64)
	cc = forms.CharField(label='Code Pays', max_length=64, initial="FR")
	org = forms.CharField(label='Organisation', max_length=64)
	orgu = forms.CharField(label='Service', max_length=64)
	state = forms.CharField(label='Région ou Département', max_length=64)
	locality = forms.CharField(label='Ville', max_length=64)
	mail = forms.CharField(label='Email', max_length=64)

class T_SSL_gen_PFX(forms.Form):
	key = forms.CharField(widget=forms.Textarea, label='La Key')
	crt = forms.CharField(widget=forms.Textarea, label='Le CRT')
	caroot = forms.CharField(widget=forms.Textarea, label='Le CARoot')
	