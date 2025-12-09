from django.shortcuts import render, redirect
from django.urls import reverse_lazy
from .models import Book
from .forms import BookForm, RegisterForm
from django.views.generic import DetailView, UpdateView, DeleteView
from django.contrib.auth.decorators import login_required, permission_required
from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from django.contrib.auth.models import User
from django.contrib.auth import login



def register(request):
    error = ''
    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            if User.objects.filter(username=username).exists():
                error = 'User with this username already exists.'
            
            else:
                user = form.save()
                
                group = form.cleaned_data['group']
                user.groups.add(group)
                
                login(request, user)
                return redirect('home')
    else:
        form = RegisterForm()
    return render(request, 'register.html', {'form': form, 'error': error})
                


@permission_required('add_book', raise_exception=True)
def add_book(request):
    error = ""
    if request.method == "POST":
        form = BookForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("home")
        else:
            error = form.errors
    form = BookForm()
    return render(request, "add_book.html", {"form": form, "error": error})


class BookDetailView(DetailView):
    model = Book
    template_name = "more_book.html"
    context_object_name = "book"


class BookUpdateView(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    model = Book
    template_name = "add_book.html"
    form_class = BookForm
    permission_required = "library.change_book"


class BookDeleteView(LoginRequiredMixin, PermissionRequiredMixin, DeleteView):
    model = Book
    template_name = "delete_book.html"
    success_url = reverse_lazy("home")
    permission_required = "library.delete_book"


def index(request):
    books = Book.objects.all()

    search_data = request.GET.get("search", "").strip().lower()
    if search_data:
        books = list(books)
        books = [b for b in books if search_data in b.title.lower()]

    sort = request.GET.get("sort")
    if sort == "date_added":
        books = books.order_by("date_added")
    elif sort == "-date_added":
        books = books.order_by("-date_added")
    elif sort == "author":
        books = books.order_by("author")
    elif sort == "-author":
        books = books.order_by("-author")

    return render(request, "index.html", {"books": books})

