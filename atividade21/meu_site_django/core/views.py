from django.shortcuts import render

def home(request):
    lista_nomes = ['Gabriel', 'Pedro', 'Antônio', 'Rafael', 'Fabricyo']
    context = {
        'nomes': lista_nomes
    }
    return render(request, 'core/home.html', context)

def sobre(request):
    return render(request, 'core/sobre.html')

def contato(request):
    return render(request, 'core/contato.html')