from django.urls import path, re_path
from django.views.generic import RedirectView, TemplateView

from t_ssl import views

urlpatterns = [

	#decode
	path('decode_crt', views.t_ssl_decode_crt, name='t_ssl_decode_crt'),
	path('decode_csr', views.t_ssl_decode_csr, name='t_ssl_decode_csr'),


]
