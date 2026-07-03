from django.shortcuts import render

# Create your views here.
def calculadora(request):
    context = {}

    if request.method == 'POST':
        try:
            peso_txt = request.POST.get('peso', '').replace(',', '.')
            altura_txt = request.POST.get('altura', '').replace(',', '.')

            peso = float(peso_txt)
            altura = float(altura_txt)

            imc = peso / (altura ** 2)

            categoria = ''
            if imc < 18.5:
                categoria = 'magreza'
            elif 18.5 <= imc <= 24.9:
                categoria = 'normal'
            elif 25.0 <= imc <= 29.9:
                categoria = 'sobrepeso'
            elif 30.0 <= imc <= 39.9:
                categoria = 'obesidade'
            else:
                categoria = 'grave'
            
            context = {
                'resultado': True,
                'imc': imc,
                'categoria': categoria,
                'peso': peso_txt,
                'altura': altura_txt,
            }
        except ValueError:
            context['erro'] = 'Por favor, digite apenas números válidos.'
    return render(request, 'core/index.html', context)