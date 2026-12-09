from django.conf import settings
from django.db import models


class Contact(models.Model):
    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='contacts',
        verbose_name='usuário',
    )
    name = models.CharField('nome', max_length=120)
    phone = models.CharField('telefone', max_length=30, blank=True)
    email = models.EmailField('e-mail', blank=True)
    company = models.CharField('empresa', max_length=120, blank=True)
    notes = models.TextField('observações', blank=True)
    created_at = models.DateTimeField('criado em', auto_now_add=True)
    updated_at = models.DateTimeField('atualizado em', auto_now=True)

    class Meta:
        ordering = ['name']
        verbose_name = 'contato'
        verbose_name_plural = 'contatos'

    def __str__(self):
        return self.name
