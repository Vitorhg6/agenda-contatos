from django.urls import path

from . import views

urlpatterns = [
    path('', views.ContactListView.as_view(), name='home'),
    path('contatos/novo/', views.ContactCreateView.as_view(), name='contact_create'),
    path('contatos/<int:pk>/editar/', views.ContactUpdateView.as_view(), name='contact_update'),
    path('contatos/<int:pk>/excluir/', views.ContactDeleteView.as_view(), name='contact_delete'),
]
