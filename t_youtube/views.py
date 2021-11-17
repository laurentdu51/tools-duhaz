from django.urls import reverse
from django.core.exceptions import ObjectDoesNotExist, MultipleObjectsReturned
from django.http import HttpResponseRedirect, HttpResponse

from django.utils.text import capfirst

from django.template import Context, loader, RequestContext, Template
from django.template.defaultfilters import slugify

from django.db.models import Q, Count

from t_youtube.forms import *
from core.views import gen_page_base, gen_page_sys

import datetime, time
import urllib

def get_id_youyou(url_video):
	
	v_id = url_video.split("/")[-1]
	v_id = v_id.split("=")[-1]
	v_id = v_id.replace("\x00", "")
	return v_id

def rm_video_img(v_id):
	import os

	my_file = "../data/media/"+ str(v_id)
	my_file_jpeg = my_file + ".jpg"
	my_file_png = my_file + ".png"
	my_file_resize = my_file + "_resize.jpg"
	my_file_with_logo = my_file + "+logo.png"

	try:
		os.remove(my_file_jpeg)
	except:
		print("?? no picture")
	try:
		os.remove(my_file_png)
	except:
		print("?? no picture")
	try:
		os.remove(my_file_resize)
	except:
		print("?? no picture")
	try:
		os.remove(my_file_with_logo)
	except:
		print("?? no picture")

	return "ok"

def get_video_img(v_id):
	
	import os.path
	import requests
	import shutil
	
	my_file = "/mnt/projet/duhaz_tools/static/media/"+ str(v_id)
	my_file_png = my_file + ".png"
	my_file_jpeg =my_file + ".jpg"
	
	check_if = os.path.isfile(my_file_png)
	if check_if is True:
		#print("Image in cache")
		video_pic = my_file
		
	else :
		#print("Image not in cache")
		video_pic = "https://i.ytimg.com/vi/" + str(v_id) +"/maxresdefault.jpg"
		response = requests.get(video_pic, stream=True)
		with open(my_file_jpeg, 'wb') as out_file:
			shutil.copyfileobj(response.raw, out_file)
		del response
		#print("Image download on jpeg")
		
		#print("debut conversion to png")
		from PIL import Image
		
		image = Image.open(my_file_jpeg)
		image.save(my_file_png, format="PNG")
		
		
	#my_file_png = my_file_png.replace('./','/')
	print(my_file_png)
	my_file_png = my_file_png.replace('/mnt/projet/duhaz_tools','')
	print(my_file_png)

	return my_file_png

def resize_img(v_id):

	from PIL import Image

	#variable
	basewidth  = 640
	my_file = "/mnt/projet/duhaz_tools/static/media/"+ str(v_id)
	my_file_jpeg = my_file + ".jpg"
	my_file_resize = my_file + "_resize.jpg"


	img = Image.open(my_file_jpeg)

	wpercent = (basewidth / float(img.size[0]))
	hsize = int((float(img.size[1]) * float(wpercent)))
	img = img.resize((basewidth, hsize), Image.ANTIALIAS)

	img.save(my_file_resize)

	return str(v_id)+"_resize.jpg"

def edit_video_image(v_id, img_txt, logo_img, img_txt_black, img_txt_size):

	from PIL import Image

	if img_txt != "":
		#img_txt = img_txt.encode('utf-8')
		print("ImageFont and ImageDraw Loaded")
		from PIL import ImageFont, ImageDraw

	import os.path

	my_file = "/mnt/projet/duhaz_tools/static/media/"+ str(v_id)
	url_my_file_png = my_file + ".png"

	url_my_file_out = my_file + "+logo.png"

	#check if is on local
	check_if = os.path.isfile(url_my_file_png) 
	if check_if is False:
		local = get_video_img(v_id)
	
	my_file_png = Image.open(url_my_file_png)
	my_file_box = my_file_png.getbbox()

	if logo_img != "no":
		url_my_logo = "/mnt/projet/duhaz_tools/static/media/" + logo_img
		my_logo = Image.open(url_my_logo)
	
		wsize = int(min(my_file_png.size[0], my_file_png.size[1]) * 0.75)
		wpercent = (wsize / float(my_logo.size[0]))
		hsize = int((float(my_logo.size[1]) * float(wpercent)))
		
		my_logo_resize = my_logo.resize((wsize, hsize))		
		
		#my_logo_box = my_logo_resize.getbbox()
		# right bottom corner
		# box = (my_file_box[2] - my_logo_box[2], my_file_box[3] - my_logo_box[3])
	
		# left top corner
		box = ( 0, 0)
		my_file_png.paste(my_logo_resize, box, my_logo_resize)
	
	if img_txt != "":
				
		if img_txt_black == "1":
			print("Adding Fond to text")
			url_img_txt_black = "/mnt/projet/duhaz_tools/static/media/Font_Text_Img.png"
			my_img_txt_black = Image.open(url_img_txt_black)
			my_img_txt_black.resize((my_file_png.size[0], my_file_png.size[1]))
			box = ( 0, 0)
			my_file_png.paste(my_img_txt_black, box, my_img_txt_black)
			
		font = ImageFont.truetype('/mnt/projet/duhaz_tools/static/fonts/IndieFlower.ttf', int(img_txt_size))
		my_file_draw = ImageDraw.Draw(my_file_png)
		box = (20, my_file_box[3] - (int(img_txt_size)+90))
		#print(box)
		
		my_file_draw.text(box,img_txt,(255,255,255),font=font)
		
		
	my_file_png.save(url_my_file_out, format="PNG")
	url_my_file_out = url_my_file_out.replace('/mnt/projet/duhaz_tools','')

	return url_my_file_out

def youyoutools_partage(request,v_id):
		
	template = loader.get_template('you_part.html')
	page = gen_page_sys('les-outils-pour-youtube')
	page.p_adresse = reverse('youyoutools_partage')
	
	if request.method == 'POST':
		page.form = Video_youtube(request.POST)
		if page.form.is_valid():
			url_video = page.form.cleaned_data['url_video']
			v_id = get_id_youyou(url_video)
			return HttpResponseRedirect(reverse('youyoutools_partage_vid', args=(v_id, )))
		
	if v_id == "0":
		page.p_titre = "Partage ma video"
		page.meta_title = page.p_titre
		page.p_contenu = "Retrouver une vidéo Youtube avec un lien hors Youtube. Et partager la sur Twitter, Facebook et Google Plus."
		page.p_description = page.p_contenu
		page.p_mots_clefs = "partager youtube fr youtubeur video facebook twitter google outils"
		page.form = Video_youtube()
	
	else:
		import urllib3
		from bs4 import BeautifulSoup

		http = urllib3.PoolManager()

		url="https://www.youtube.com/watch?v="+str(v_id)

		f = http.request('GET', url)
		soup = BeautifulSoup(f.data, features="html.parser")
		
		try:
			description = soup.find("meta", itemprop="description")
			description = description["content"]
			#print(description)
		except:
			description = "Error"
		
		try:
			titre = soup.title.string
			titre = titre.replace(' - YouTube','')
			#print(titre)
		except:
			titre = "Error"

		#titre = re.search( "<title>(.*)</title>", f).group(1)

		page.p_titre = titre
		page.meta_title = page.p_titre
		page.p_contenu = description
		page.p_description = page.p_contenu
		page.p_mots_clefs = "vignettes migrnature video hd youtube youtubeur outils facebook twitter google"
		page.form = Video_youtube(initial={'url_video': v_id})
	
	page.p_contenu = page.p_description
	html = template.render({
			'page': page,
			'user': request.user,
			'v_id': v_id,
		}, request)
		
	return HttpResponse(html)
	
def youyoutools_vignettes(request,v_id):
		
	template = loader.get_template('you_image.html')
	page = gen_page_sys('les-outils-pour-youtube')
	page.p_adresse = reverse('youyoutools_vignettes')
	
	if request.method == 'POST':
		page.form = Video_youtube(request.POST)
		if page.form.is_valid():
			url_video = page.form.cleaned_data['url_video']
			v_id = get_id_youyou(url_video)
			return HttpResponseRedirect(reverse('youyoutools_vignettes_vid', args=(v_id, )))	
		
	if v_id == "0":
		page.p_titre = "Récupérer les vignettes"
		page.meta_title = page.p_titre
		page.p_description = "Avec cet outil, récupérer les vignettes sur Youtube."
		page.p_mots_clefs = "vignettes migrnature video hd youtube youtubeur outils facebook twitter google"
		v_id = ""
		page.form = Video_youtube()
	
	else:
		import urllib3
		from bs4 import BeautifulSoup

		http = urllib3.PoolManager()

		url="https://www.youtube.com/watch?v="+str(v_id)

		f = http.request('GET', url)
		soup = BeautifulSoup(f.data, features="html.parser")

		try:
			titre = soup.title.string
			titre = titre.replace(' - YouTube','')
			#print(titre)
		except:
			titre = "Error"
			
		page.p_titre = titre
		page.meta_title = page.p_titre
		page.p_description = "Avec cet outil, récupérer les vignettes sur Youtube."
		page.p_mots_clefs = "vignettes migrnature video hd youtube youtubeur outils facebook twitter google"
		page.form = Video_youtube(initial={'url_video': v_id})
	
	page.p_contenu = page.p_description
	html = template.render({
			'page': page,
			'user': request.user,
			'v_id': v_id,
		}, request)
	return HttpResponse(html)
	
def youyoutools_tags(request,v_id):
		
	template = loader.get_template('you_tags.html')
	page = gen_page_sys('les-outils-pour-youtube')
	page.p_adresse = reverse('youyoutools_tags')
		
	if request.method == 'POST':
		page.form = Video_youtube(request.POST)
		if page.form.is_valid():
			url_video = page.form.cleaned_data['url_video']
			v_id = get_id_youyou(url_video)
			return HttpResponseRedirect(reverse('youyoutools_tags_vid', args=(v_id, )))
		
	if v_id == "0":
		page.p_titre = "Récupérer les tags"
		page.meta_title = page.p_titre
		page.p_description = "Avec cet outil vous allez pouvoir récupérer les tags attaché à une vidéo YouTube."
		page.p_mots_clefs = "keywords tag video youtube youtubeur outils facebook twitter google"
		v_id = ""
		keywords = ""
		page.form = Video_youtube()
	
	else:
		import urllib3
		from bs4 import BeautifulSoup

		http = urllib3.PoolManager()

		url="https://www.youtube.com/watch?v="+str(v_id)

		f = http.request('GET', url)
		soup = BeautifulSoup(f.data, features="html.parser")

		try:
			keywords = ', '.join([ meta.attrs.get("content") for meta in soup.find_all("meta", {"property": "og:video:tag"}) ])
			print(keywords)
			keywords = keywords.split(",")
		except:
			keywords = ["Error",]

		try:
			titre = soup.title.string
			titre = titre.replace(' - YouTube','')
			#print(titre)
		except:
			titre = "Error"

		page.p_titre = titre
		page.meta_title = page.p_titre
		page.p_description = "Avec cet outil vous allez pouvoir récupérer les tags attaché à une vidéo YouTube."
		page.p_mots_clefs = "vignettes migrnature video hd youtube youtubeur outils facebook twitter google"
		page.form = Video_youtube(initial={'url_video': v_id})

	page.p_contenu = page.p_description
	html = template.render({
			'keywords':keywords,
			'page': page,
			'user': request.user,
			'v_id': v_id,
		}, request)
		
	return HttpResponse(html)
	
def youyoutools_get_img_video(request, v_id):
	
	template = loader.get_template('you_get_image.html')
	page = gen_page_sys('les-outils-pour-youtube')
	page.p_adresse = reverse('youyoutools_get_img_video')
		
	if request.method == 'POST':
		page.form = Video_youtube(request.POST)
		if page.form.is_valid():
			url_video = page.form.cleaned_data['url_video']
			v_id = get_id_youyou(url_video)
			return HttpResponseRedirect(reverse('youyoutools_get_img_video', args=(v_id, )))
		
	if v_id == "0":
		page.p_titre = "Télécharger la mignature d'une video"
		page.meta_title = page.p_titre
		page.p_description = "Avec cet outil, téléchager la mignature de votre vidéo Youtube."
		page.p_mots_clefs = "download telechargemet vignettes migrnature video hd youtube youtubeur outils facebook twitter google"
		v_id = ""
		page.form = Video_youtube()
	
	else:
		
		page.img_video = get_video_img(v_id)
		page.img_video_jpg = page.img_video.replace('png','jpg')
		
		page.p_titre = "Télécharger la mignature d'une video"
		page.meta_title = page.p_titre
		page.p_description = "Avec cet outil, téléchager la mignature de votre vidéo Youtube."
		
		page.p_mots_clefs = "download telechargemet vignettes migrnature video hd youtube youtubeur outils facebook twitter google"
		page.form = Video_youtube(initial={'url_video': v_id})
	
	page.p_contenu = page.p_description
	html = template.render({
			'page': page,
			'user': request.user,
			'v_id': v_id,
		}, request)
		
	return HttpResponse(html)
	
def youyoutools_edit_img_video(request, v_id):
	
	img_txt = request.GET.get('img_txt', '')
	if not img_txt:
		img_txt =""
	#print(img_txt)
	
	img_txt_black = request.GET.get('img_txt_black', '')
	img_txt_size = request.GET.get('img_txt_size', '')
	
	if not img_txt_black:
		img_txt_black = 0
	
	logo_img = request.GET.get('logo_img', '')
			
	template = loader.get_template('you_edit_image.html')
	page = gen_page_sys('les-outils-pour-youtube')
	page.p_adresse = reverse('youyoutools_edit_img_video')
		
	if request.method == 'POST':
		page.form = Video_youtube_plus_txt(request.POST)
		if page.form.is_valid():
			url_video = page.form.cleaned_data['url_video']
			img_txt = page.form.cleaned_data['img_txt']
			img_txt_black = page.form.cleaned_data['img_txt_black']
			img_txt_size = page.form.cleaned_data['img_txt_size']
			logo_img = page.form.cleaned_data['logo_img']
			
			if img_txt_black is True:
				img_txt_black = 1
			else:
				img_txt_black = 0
			
			v_id = get_id_youyou(url_video)
			url = reverse('youyoutools_edit_img_video', args=(v_id, ))
			
			url = url + "?logo_img=" + str(logo_img)
			
			if img_txt != "":
				img_txt = img_txt.encode("utf-8").decode("utf-8")
				url = url + "&img_txt=" + img_txt
				
			url = url + "&img_txt_black=" + str(img_txt_black) + "&img_txt_size=" + str(img_txt_size)
			
			#print(url)
			return HttpResponseRedirect(url)
		
	if v_id == "0":
		page.p_titre = "Générer la mignature d'une vidéo"
		page.meta_title = page.p_titre
		page.p_description = "Avec cet outil, vous pouvez générer la mignature de votre vidéo Youtube."
		page.p_mots_clefs = "download telechargemet vignettes migrnature video hd youtube youtubeur outils facebook twitter google"
		v_id = ""
		page.form = Video_youtube_plus_txt()
	
	else:
		
		page.img_video = edit_video_image(v_id, img_txt, logo_img, img_txt_black, img_txt_size )
		
		page.p_titre = "Générer la mignature d'une vidéo"
		page.meta_title = page.p_titre
		page.p_description = "Avec cet outil, vous pouvez générer la mignature de votre vidéo Youtube."
		page.p_mots_clefs = "download telechargemet vignettes migrnature video hd youtube youtubeur outils facebook twitter google"
		page.form = Video_youtube_plus_txt(initial={'url_video': str(v_id), 'img_txt': img_txt, 'logo_img': str(logo_img), 'img_txt_black': str(img_txt_size),'img_txt_black': str(img_txt_size) })
	
	page.p_contenu = page.p_description
	html = template.render({
			'page': page,
			'user': request.user,
			'v_id': v_id,
		}, request)
		
	return HttpResponse(html)

