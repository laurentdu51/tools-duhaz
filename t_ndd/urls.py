from django.urls import path, re_path
from django.views.generic import RedirectView, TemplateView

from t_ndd import views

urlpatterns = [

	#whois
	path('whois', views.t_ndd_whois, {'dom': "0",}, name='t_ndd_whois'),
	re_path(r'whois/(?P<dom>[a-zA-Z0-9_.,-]+)/$', views.t_ndd_whois, name='t_ndd_whois_with_dom'),
	
	#dns
	path('dig', views.t_ndd_record, {'dom': "0",}, name='t_ndd_record'),
	re_path(r'^dig/(?P<dom>[a-zA-Z0-9_.,-]+)/$', views.t_ndd_record, name='t_ndd_record_with_dom'),
	path('dig_a', views.t_ndd_a_record, {'dom': "0",}, name='t_ndd_a_record'),
	re_path(r'^dig_a/(?P<dom>[a-zA-Z0-9_.,-]+)/$', views.t_ndd_a_record, name='t_ndd_a_record_with_dom'),
	
	#ping
	#path('ping', views.t_ndd_whois, {'dom': "0",}, name='t_ndd_whois'),
	#re_path(r'^ping/(?P<dom>[a-zA-Z0-9_.,-]+)/$', views.t_ndd_whois, name='t_ndd_whois'),

]
