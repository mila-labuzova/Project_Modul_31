from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.shortcuts import redirect, get_object_or_404
from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from .models import Ad, Response
from .forms import CreateAdForm, CreateResponseForm
from .filters import AdFilter, ResponseFilter
from django.contrib.auth.decorators import login_required
from django.core.mail import send_mail
from django.conf import settings


class AdList(ListView):
    model = Ad
    template_name = 'classifieds/ad_list.html'
    context_object_name = 'ads'
    ordering = '-created_at'
    paginate_by = 20

    def get_queryset(self):
        queryset = super().get_queryset()
        self.ad_filtered = AdFilter(self.request.GET, queryset)
        return self.ad_filtered.qs

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['ad_filtered'] = self.ad_filtered
        return context


class AdDetail(DetailView):
    model = Ad
    template_name = 'classifieds/ad_detail.html'
    context_object_name = 'ad'

    # создание отклика на странице с детальным содержанием объявления
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['form'] = CreateResponseForm()
        context['responses'] = (self.object.response.filter(status='accepted')
                                .select_related('user').order_by('-created_at'))

        return context

    def post(self, request, *args, **kwargs):
        self.object = self.get_object()

        if not request.user.is_authenticated:
            return redirect('account_login')

        form = CreateResponseForm(request.POST)

        # автоматически добавляем поля автора и объявления при сохранении отклика
        if form.is_valid():
            response = form.save(commit=False)
            response.user = request.user
            response.ad = self.object
            response.save()
        return redirect('ad', pk=self.object.pk)

        context = self.get_context_data()
        context['form'] = form
        return self.render_to_response(context)


class AdCreate(LoginRequiredMixin, CreateView):
    form_class = CreateAdForm
    model = Ad
    template_name = 'classifieds/ad_create_or_edit.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Создание объявления'
        return context

    # в поле "автор" автоматически присваиваем авторизованного пользователя
    def form_valid(self, form):
        form.instance.author = self.request.user
        return super().form_valid(form)


class AdEdit(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    form_class = CreateAdForm
    model = Ad
    template_name = 'classifieds/ad_create_or_edit.html'
    context_object_name = 'ad'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Редактирование объявления'
        return context

    # проверка для UserPassesTestMixin, чтобы редактировать объявление можно было только автору
    def test_func(self):
        ad = self.get_object()
        return self.request.user == ad.author


class AdDelete(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
    model = Ad
    template_name = 'classifieds/ad_delete.html'
    context_object_name = 'ad'
    success_url = reverse_lazy('ads')

    # проверка для UserPassesTestMixin, чтобы удалять объявление можно было только автору
    def test_func(self):
        ad = self.get_object()
        return self.request.user == ad.author


class AuthorResponsesList(LoginRequiredMixin, ListView):
    model = Response
    template_name = 'classifieds/author_responses.html'
    context_object_name = 'responses'
    ordering = ['-created_at']

    # фильтрация откликов по объявлению
    def get_queryset(self):
        queryset = (Response.objects.filter(ad__author=self.request.user)
                    .select_related('ad', 'user').order_by('-created_at'))
        self.filterset = ResponseFilter(self.request.GET, queryset=queryset,
                                        user=self.request.user)
        return self.filterset.qs

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['filterset'] = self.filterset
        return context


# функция принятия отклика
@login_required
def accept_response(request, pk):
    response = get_object_or_404(Response,id=pk)
    response.status = 'accepted'
    response.save()

    # отправка уведомления о принятии отклика
    html_content = (
        f'<p>Привет, {response.user.username}!</p>'
        '<p>Автор принял Ваш отклик на объявление</p>'
        f'<a href="http://127.0.0.1:8000/ad/{response.ad.id}">{response.ad.title}</a>'
    )
    send_mail(
        subject='Ваш отклик принят',
        message=(f'Автор принял Ваш отклик на объявление'),
        html_message=html_content,
        from_email=settings.DEFAULT_FROM_EMAIL,
        recipient_list=[response.user.email],
    )

    return redirect('my_responses')


# функция отклонения отклика
@login_required
def reject_response(request, pk):
    response = get_object_or_404(Response, id=pk)
    response.status = 'rejected'
    response.save()

    return redirect('my_responses')