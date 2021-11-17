from django.shortcuts import render
from django.template import loader
from django.urls import reverse
from django.http import HttpResponse, HttpResponseRedirect
from django.contrib import messages


from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from django.contrib.auth.models import User

from t_ndd.forms import *
from core.views import gen_page_base, gen_page_sys

import subprocess

def clean_ndd(dom):
	dom = dom.replace("http://", "").replace("https://", "")
	dom = dom.split('/')[0]
	#dom = dom.encode("idna")
	return dom

def clean_output(output):
	output = output.replace('\\t', '&emsp;').replace('\\n', '<br>').replace('b"','').replace('b\'','').replace('\'','').replace('"','')
	return output

def t_ndd_whois(request,dom):
	
	template = loader.get_template('page.html')
	page = gen_page_base()
	page.p_adresse = reverse('t_ndd_whois')
	page.p_titre = "Whois d'un nom de domaine"
	page.p_contenu = "Cette outil va vous permettre de réaliser un Whois d'un nom de domaine"
	page.p_right = "<div class=\"d-grid gap-2\"><a class=\"btn btn-primary\" href=\"/ssl\" role=\"button\"><i class=\"fas fa-undo-alt\"></i> Retour</a></div>"
	
	if request.method == 'POST':
		page.form = T_NDD_Dom(request.POST)
		if page.form.is_valid():
			dom = page.form.cleaned_data['dom']
			dom = clean_ndd(dom).replace("www.", "")
			return HttpResponseRedirect(reverse('t_ndd_whois_with_dom', args=(dom, )))
		
	if dom == "0":
		page.form = T_NDD_Dom()
	else:
		cmd = subprocess.Popen(["whois", dom], stdout=subprocess.PIPE)
		page.output, page.err = cmd.communicate()
		page.output = str(page.output)
		page.output = clean_output(page.output)
		page.form = T_NDD_Dom(initial={'dom': dom})

	html = template.render({
			'page': page,
			'dom': dom,
			'user': request.user,
		}, request)
		
	return HttpResponse(html)

def t_ndd_record(request,dom):
	
	template = loader.get_template('page.html')
	page = gen_page_base()
	page.p_adresse = reverse('t_ndd_record')
	page.p_titre = "Test d'un enregistrement DNS"
	page.p_contenu = "Cette outil va vous permettre de réaliser un DIG d'un enregistrement de nom de domaine sur un serveur de Google"
	page.p_right = "<div class=\"d-grid gap-2\"><a class=\"btn btn-primary\" href=\"/ssl\" role=\"button\"><i class=\"fas fa-undo-alt\"></i> Retour</a></div>"
	
	if request.method == 'POST':
		page.form = T_NDD_Record(request.POST)
		if page.form.is_valid():
			dom = page.form.cleaned_data['dom']
			dom = clean_ndd(dom)
			return HttpResponseRedirect(reverse('t_ndd_record_with_dom', args=(dom, )))
		
	if dom == "0":
		page.form = T_NDD_Record()
	else:
		cmd = subprocess.Popen(["dig", dom, "ANY", "@8.8.8.8"], stdout=subprocess.PIPE)
		page.output, page.err = cmd.communicate()
		page.output = str(page.output)
		page.output = clean_output(page.output)
		page.form = T_NDD_Record(initial={'dom': dom})

	html = template.render({
			'page': page,
			'dom': dom,
			'user': request.user,
		}, request)
		
	return HttpResponse(html)

def t_ndd_a_record(request,dom):
	
	template = loader.get_template('page.html')
	page = gen_page_base()
	page.p_adresse = reverse('t_ndd_a_record')
	page.p_titre = "Test d'un enregistrement DNS"
	page.p_contenu = "Cette outil va vous permettre de réaliser un DIG d'un enregistrement de nom de domaine sur un serveur de Google"
	page.p_right = "<div class=\"d-grid gap-2\"><a class=\"btn btn-primary\" href=\"/noms_de_domaine\" role=\"button\"><i class=\"fas fa-undo-alt\"></i> Retour</a></div>"
	
	if request.method == 'POST':
		page.form = T_NDD_Record(request.POST)
		if page.form.is_valid():
			dom = page.form.cleaned_data['dom']
			dom = clean_ndd(dom)
			return HttpResponseRedirect(reverse('t_ndd_a_record_with_dom', args=(dom, )))
		
	if dom == "0":
		page.form = T_NDD_Record()
	else:
		cmd = subprocess.Popen(["dig", dom, "A", dom, "AAAA", "@8.8.8.8", "+short" ], stdout=subprocess.PIPE)
		page.output, page.err = cmd.communicate()
		page.output = str(page.output)
		page.output = clean_output(page.output)
		page.output = "<p>IPv4 et ou IPv6, présent dans les DNS pour le nom de domain</p>" + page.output
		page.form = T_NDD_Record(initial={'dom': dom})

	html = template.render({
			'page': page,
			'dom': dom,
			'user': request.user,
		}, request)
		
	return HttpResponse(html)