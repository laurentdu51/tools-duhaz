from django import forms

LOGO_CHOICES = (
		(u'no', u'Non'),
		(u'Logo_Django.png', u'Django'),
		(u'Logo_Macos.png', u'Macos'),
		(u'Logo_Green-Cities.png', u'Cities Skyline'),
		(u'Logo_Rimworld.png', u'Rimworld'),
		(u'Logo_SimAirport.png', u'SimAirport'),
		(u'Logo_Startupcompany.png', u'Startup Company'),
)

class Video_youtube(forms.Form):
	url_video= forms.CharField(label='Url de la vidéo', max_length=128)

class Video_youtube_plus_txt(forms.Form):
	url_video = forms.CharField(label='Url de la vidéo', max_length=64)
	logo_img = forms.ChoiceField(label='Ajouter le logo à image ?', choices=LOGO_CHOICES, )
	img_txt_black = forms.BooleanField(label='Ajout fond pour le text ?', required=False)
	img_txt_size = forms.IntegerField(label='Taille de la  fond pour le text', min_value=20, max_value=100, initial=80)
	img_txt = forms.CharField(label='Text à ajouter sur la vidéo', required=False, max_length=64)

	
