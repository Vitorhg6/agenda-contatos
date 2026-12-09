from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.messages.views import SuccessMessageMixin
from django.db.models import Q
from django.db.models.functions import Lower
from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, ListView, UpdateView

from .forms import ContactForm
from .models import Contact


class OwnerContactMixin(LoginRequiredMixin):
    """Exige login e limita as consultas aos contatos do usuário logado."""

    model = Contact

    def get_queryset(self):
        return Contact.objects.filter(owner=self.request.user)


class ContactListView(OwnerContactMixin, ListView):
    context_object_name = 'contacts'

    def get_search_term(self):
        return self.request.GET.get('q', '').strip()

    def get_queryset(self):
        queryset = super().get_queryset()
        term = self.get_search_term()
        if term:
            queryset = queryset.filter(
                Q(name__icontains=term)
                | Q(phone__icontains=term)
                | Q(email__icontains=term)
            )
        return queryset.order_by(Lower('name'))

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['q'] = self.get_search_term()
        return context


class ContactCreateView(OwnerContactMixin, SuccessMessageMixin, CreateView):
    form_class = ContactForm
    success_url = reverse_lazy('home')
    success_message = 'Contato cadastrado com sucesso.'

    def form_valid(self, form):
        form.instance.owner = self.request.user
        return super().form_valid(form)


class ContactUpdateView(OwnerContactMixin, SuccessMessageMixin, UpdateView):
    form_class = ContactForm
    success_url = reverse_lazy('home')
    success_message = 'Contato atualizado com sucesso.'


class ContactDeleteView(OwnerContactMixin, SuccessMessageMixin, DeleteView):
    success_url = reverse_lazy('home')
    success_message = 'Contato excluído com sucesso.'
