from django.shortcuts import render
from django.template import loader
from django.urls import reverse
from django.http import HttpResponse, HttpResponseRedirect
from django.conf import settings
from django.contrib import messages


from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from django.contrib.auth.models import User

from t_ssl.forms import *
from core.views import gen_page_base, gen_page_sys

import subprocess
import os

SSL_TMP_DIR = os.path.join(str(settings.BASE_DIR), "static", "ssl")

def clean_output(output):
	output = output.replace('\\t', '&emsp;').replace('\\n', '<br>').replace('b"','').replace('b\'','').replace('\'','').replace('"','')
	return output

def t_ssl_decode_csr(request):

	template = loader.get_template('page.html')
	page = gen_page_base()
	page.form = T_SSL_decode_CSR()
	page.p_adresse = reverse('t_ssl_decode_csr')
	page.p_titre = "Décodage d'un CSR"
	page.p_contenu = "Cette outil va vous permettre de décodé un CSR"
	page.p_right = "<p><i class=\"fas fa-exclamation-triangle\"></i> Je vous informe que je ne conservons aucune données transmises ou décodés par cet outil.</p><div class=\"d-grid gap-2\"><a class=\"btn btn-primary\" href=\"/noms_de_domaine\" role=\"button\"><i class=\"fas fa-undo-alt\"></i> Retour</a></div>"
	
	if request.method == 'POST':
		page.form = T_SSL_decode_CSR(request.POST)
		if page.form.is_valid():
			decode = page.form.cleaned_data['decode']
			
			os.makedirs(SSL_TMP_DIR, exist_ok=True)
			csr_url = os.path.join(SSL_TMP_DIR, "tmp.txt")
			
			fichier = open(csr_url, "w") #recriture decode
			csr = fichier.write(decode)
			fichier.close()

			cmd = subprocess.Popen(["openssl", "req", "-in", csr_url, "-noout", "-text"], stdout=subprocess.PIPE)
			page.output, page.err = cmd.communicate()
			page.output = clean_output(str(page.output))
			os.remove(csr_url)


	html = template.render({
		'page': page,
		'user': request.user,
		}, request)
		
	return HttpResponse(html)

def t_ssl_decode_crt(request):

	template = loader.get_template('page.html')
	page = gen_page_base()
	page.form = T_SSL_decode_CRT()
	page.p_adresse = reverse('t_ssl_decode_crt')
	page.p_titre = "Décodage d'un CRT"
	page.p_contenu = "Cette outil va vous permettre de décodé un CRT"
	page.p_right = "<p><i class=\"fas fa-exclamation-triangle\"></i> Je vous informe que je ne conservons aucune données transmises ou décodés par cet outil.</p><div class=\"d-grid gap-2\"><a class=\"btn btn-primary\" href=\"/noms_de_domaine\" role=\"button\"><i class=\"fas fa-undo-alt\"></i> Retour</a></div>"
	
	if request.method == 'POST':
		page.form = T_SSL_decode_CRT(request.POST)
		if page.form.is_valid():
			decode = page.form.cleaned_data['decode']
			
			os.makedirs(SSL_TMP_DIR, exist_ok=True)
			csr_url = os.path.join(SSL_TMP_DIR, "tmp.txt")
			
			fichier = open(csr_url, "w")
			csr = fichier.write(decode)
			fichier.close()

			cmd = subprocess.Popen(["openssl", "x509", "-in", csr_url, "-noout", "-text"], stdout=subprocess.PIPE)
			page.output, page.err = cmd.communicate()
			page.output = clean_output(str(page.output))
			os.remove(csr_url)

	html = template.render({
		'page': page,
		'user': request.user,
		}, request)
		
	return HttpResponse(html)
	