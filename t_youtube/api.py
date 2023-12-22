from django.http import HttpResponse
from django.template import Context, loader, RequestContext, Template


def clean_cache_img(request, v_id):
	import os

	#remove jpg
	my_file = "./data.duhaz.fr/media/"+str(v_id)+".jpg"
	try:
		os.remove(my_file)
	except:
		print("?? no picture")
    
	#remove png
	my_file = "./data.duhaz.fr/media/"+str(v_id)+".png"
	try:
		os.remove(my_file)
	except:
		print("?? no picture")
	
	return HttpResponse("OK")

