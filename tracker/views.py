from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.db.models import Sum, Count, Q
from django.http import JsonResponse
from .models import Category, Subscription, Tip
from .forms import SubscriptionForm, CategoryForm, TipForm


def is_admin(user):
    return user.is_staff or user.is_superuser


# ─── PUBLIC VIEWS ───────────────────────────────────────────────

def landing(request):
    subscriptions = Subscription.objects.select_related('category').all()
    categories = Category.objects.annotate(sub_count=Count('subscriptions')).filter(sub_count__gt=0)
    popular = subscriptions.filter(is_popular=True)[:6]
    tips = Tip.objects.all()[:4]

    cat_filter = request.GET.get('category')
    search = request.GET.get('search', '')
    if cat_filter:
        subscriptions = subscriptions.filter(category__id=cat_filter)
    if search:
        subscriptions = subscriptions.filter(Q(name__icontains=search) | Q(description__icontains=search))

    context = {
        'subscriptions': subscriptions,
        'categories': categories,
        'popular': popular,
        'tips': tips,
        'selected_cat': cat_filter,
        'search': search,
        'total_count': Subscription.objects.count(),
    }
    return render(request, 'tracker/landing.html', context)


def subscription_detail(request, pk):
    sub = get_object_or_404(Subscription, pk=pk)
    related = Subscription.objects.filter(category=sub.category).exclude(pk=pk)[:4]
    return render(request, 'tracker/detail.html', {'sub': sub, 'related': related})


def about(request):
    stats = {
        'total_subs': Subscription.objects.count(),
        'total_cats': Category.objects.count(),
        'total_tips': Tip.objects.count(),
    }
    return render(request, 'tracker/about.html', {'stats': stats})


# ─── AUTH ───────────────────────────────────────────────────────

def admin_login(request):
    if request.user.is_authenticated and is_admin(request.user):
        return redirect('dashboard')
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user and is_admin(user):
            login(request, user)
            return redirect('dashboard')
        else:
            messages.error(request, 'Username/password salah atau bukan admin.')
    return render(request, 'admin_panel/login.html')


def admin_logout(request):
    logout(request)
    return redirect('landing')


# ─── ADMIN DASHBOARD VIEWS ──────────────────────────────────────

@login_required(login_url='admin_login')
@user_passes_test(is_admin, login_url='admin_login')
def dashboard(request):
    total_subs = Subscription.objects.count()
    total_cats = Category.objects.count()
    popular_count = Subscription.objects.filter(is_popular=True).count()
    recent = Subscription.objects.select_related('category').order_by('-created_at')[:5]
    cats_with_count = Category.objects.annotate(sub_count=Count('subscriptions')).order_by('-sub_count')

    context = {
        'total_subs': total_subs,
        'total_cats': total_cats,
        'popular_count': popular_count,
        'recent': recent,
        'cats_with_count': cats_with_count,
    }
    return render(request, 'admin_panel/dashboard.html', context)


# Subscription CRUD
@login_required(login_url='admin_login')
@user_passes_test(is_admin, login_url='admin_login')
def sub_list(request):
    search = request.GET.get('search', '')
    subs = Subscription.objects.select_related('category').all()
    if search:
        subs = subs.filter(Q(name__icontains=search) | Q(category__name__icontains=search))
    return render(request, 'admin_panel/sub_list.html', {'subs': subs, 'search': search})


@login_required(login_url='admin_login')
@user_passes_test(is_admin, login_url='admin_login')
def sub_create(request):
    form = SubscriptionForm(request.POST or None)
    if form.is_valid():
        form.save()
        messages.success(request, 'Subscription berhasil ditambahkan!')
        return redirect('sub_list')
    return render(request, 'admin_panel/sub_form.html', {'form': form, 'action': 'Tambah'})


@login_required(login_url='admin_login')
@user_passes_test(is_admin, login_url='admin_login')
def sub_edit(request, pk):
    sub = get_object_or_404(Subscription, pk=pk)
    form = SubscriptionForm(request.POST or None, instance=sub)
    if form.is_valid():
        form.save()
        messages.success(request, 'Subscription berhasil diperbarui!')
        return redirect('sub_list')
    return render(request, 'admin_panel/sub_form.html', {'form': form, 'action': 'Edit', 'sub': sub})


@login_required(login_url='admin_login')
@user_passes_test(is_admin, login_url='admin_login')
def sub_delete(request, pk):
    sub = get_object_or_404(Subscription, pk=pk)
    if request.method == 'POST':
        sub.delete()
        messages.success(request, 'Subscription berhasil dihapus!')
        return redirect('sub_list')
    return render(request, 'admin_panel/confirm_delete.html', {'obj': sub, 'type': 'Subscription'})


# Category CRUD
@login_required(login_url='admin_login')
@user_passes_test(is_admin, login_url='admin_login')
def cat_list(request):
    cats = Category.objects.annotate(sub_count=Count('subscriptions')).all()
    return render(request, 'admin_panel/cat_list.html', {'cats': cats})


@login_required(login_url='admin_login')
@user_passes_test(is_admin, login_url='admin_login')
def cat_create(request):
    form = CategoryForm(request.POST or None)
    if form.is_valid():
        form.save()
        messages.success(request, 'Kategori berhasil ditambahkan!')
        return redirect('cat_list')
    return render(request, 'admin_panel/cat_form.html', {'form': form, 'action': 'Tambah'})


@login_required(login_url='admin_login')
@user_passes_test(is_admin, login_url='admin_login')
def cat_edit(request, pk):
    cat = get_object_or_404(Category, pk=pk)
    form = CategoryForm(request.POST or None, instance=cat)
    if form.is_valid():
        form.save()
        messages.success(request, 'Kategori berhasil diperbarui!')
        return redirect('cat_list')
    return render(request, 'admin_panel/cat_form.html', {'form': form, 'action': 'Edit', 'cat': cat})


@login_required(login_url='admin_login')
@user_passes_test(is_admin, login_url='admin_login')
def cat_delete(request, pk):
    cat = get_object_or_404(Category, pk=pk)
    if request.method == 'POST':
        cat.delete()
        messages.success(request, 'Kategori berhasil dihapus!')
        return redirect('cat_list')
    return render(request, 'admin_panel/confirm_delete.html', {'obj': cat, 'type': 'Kategori'})


# Tips CRUD
@login_required(login_url='admin_login')
@user_passes_test(is_admin, login_url='admin_login')
def tip_list(request):
    tips = Tip.objects.all()
    return render(request, 'admin_panel/tip_list.html', {'tips': tips})


@login_required(login_url='admin_login')
@user_passes_test(is_admin, login_url='admin_login')
def tip_create(request):
    form = TipForm(request.POST or None)
    if form.is_valid():
        form.save()
        messages.success(request, 'Tips berhasil ditambahkan!')
        return redirect('tip_list')
    return render(request, 'admin_panel/tip_form.html', {'form': form, 'action': 'Tambah'})


@login_required(login_url='admin_login')
@user_passes_test(is_admin, login_url='admin_login')
def tip_edit(request, pk):
    tip = get_object_or_404(Tip, pk=pk)
    form = TipForm(request.POST or None, instance=tip)
    if form.is_valid():
        form.save()
        messages.success(request, 'Tips berhasil diperbarui!')
        return redirect('tip_list')
    return render(request, 'admin_panel/tip_form.html', {'form': form, 'action': 'Edit', 'tip': tip})


@login_required(login_url='admin_login')
@user_passes_test(is_admin, login_url='admin_login')
def tip_delete(request, pk):
    tip = get_object_or_404(Tip, pk=pk)
    if request.method == 'POST':
        tip.delete()
        messages.success(request, 'Tips berhasil dihapus!')
        return redirect('tip_list')
    return render(request, 'admin_panel/confirm_delete.html', {'obj': tip, 'type': 'Tips'})
