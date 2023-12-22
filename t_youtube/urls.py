from django.urls import path, re_path
from django.views.generic import RedirectView, TemplateView

from t_youtube import views
from t_youtube import api as api

urlpatterns = [

	#partage
	path('partage', views.youyoutools_partage, {'v_id': "0",}, name='youyoutools_partage'),
	re_path(r'partage/(?P<v_id>[a-zA-Z0-9_.,-]+)/$', views.youyoutools_partage, name='youyoutools_partage_vid'),
	
	#get vignettes
	path('vignettes/', views.youyoutools_vignettes, {'v_id': "0",}, name='youyoutools_vignettes'),
	re_path(r'^vignettes/(?P<v_id>[a-zA-Z0-9_.,-]+)/$', views.youyoutools_vignettes, name='youyoutools_vignettes_vid'),
	
	#get tags
	path('tags', views.youyoutools_tags, {'v_id': "0",}, name='youyoutools_tags'),
	re_path(r'^tags/(?P<v_id>[a-zA-Z0-9_.,-]+)/$', views.youyoutools_tags, name='youyoutools_tags_vid'),
	
	#get_img_video
	path('get_img_video', views.youyoutools_get_img_video, {'v_id': "0",}, name='youyoutools_get_img_video'),
	re_path(r'^get_img_video/(?P<v_id>[a-zA-Z0-9_.,-]+)/$', views.youyoutools_get_img_video, name='youyoutools_get_img_video'),
	
	#edit_an_image
	path('edit_img_video', views.youyoutools_edit_img_video, {'v_id': "0",}, name='youyoutools_edit_img_video'),
	re_path(r'^edit_img_video/(?P<v_id>[a-zA-Z0-9_.,-]+)/$', views.youyoutools_edit_img_video, name='youyoutools_edit_img_video'),
	
	
	#appel_api
	re_path(r'^api/clean_cache_img/(?P<v_id>[a-zA-Z0-9_.,-]+)/$', api.clean_cache_img, name='api_youyoutools_clean_cache_img'),
	
]
