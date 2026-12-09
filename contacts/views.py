from django.contrib.auth.mixins import LoginRequiredMixin
from django.db.models import Q
from django.db.models.functions import Lower
from django.views.generic import ListView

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
