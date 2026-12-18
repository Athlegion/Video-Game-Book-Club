from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm

def account(request):
    form = UserCreationForm()

    if request.method == 'POST':
        form = UserCreationForm(request.POST)

        if form.is_valid():
            form.save()
            redirect('home')
        else:
            form = UserCreationForm()

    return render(request, 'Register.html', {'form': form})
