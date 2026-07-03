from django.shortcuts import render

# Create your views here.
def sistema_combustivel(request):
    context = {}

    if request.method == 'POST':
        try:
            carro = request.POST.get('carro', '')
            valor = float(request.POST.get('valor').replace(',', '.'))
            km_atual = float(request.POST.get('km_atual').replace(',', '.'))
            tipo_combustivel = request.POST.get('opcao_combustivel')

            PRECO_ALCOOL = 3.15
            PRECO_GASOLINA = 4.05
            CONSUMO_ALCOOL = 10.5
            CONSUMO_GASOLINA = 12.5

            litros = 0
            distancia_percorrer = 0

            if tipo_combustivel == 'alcool':
                litros = valor / PRECO_ALCOOL
                distancia_percorrer = litros * CONSUMO_ALCOOL
            elif tipo_combustivel == 'gasolina':
                litros = valor / PRECO_GASOLINA
                distancia_percorrer = litros * CONSUMO_GASOLINA

            km_final = km_atual + distancia_percorrer

            mensagem = f'Seu {carro} irá rodar {int(distancia_percorrer)}km, com R$ {valor:.2f}, e terá {int(km_final)}km'
            context = {
                'mensagem': mensagem,
                'carro': carro,
                'valor': valor,
                'km_atual': km_atual,
                'tipo_selecionado': tipo_combustivel
            }
        except (ValueError, TypeError):
            context['erro'] = "Por favor preencha todos os valores corretamente."
    return render(request, 'core/combustivel.html', context)