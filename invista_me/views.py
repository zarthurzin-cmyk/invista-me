from django.shortcuts import render , redirect , HttpResponse
from .models import Investimento
from .forms import InvestimentoForm
from django.contrib.auth.decorators import login_required

# Create your views here.



def investimento_registrado(request):
    investimento = {
        'tipo_investimento' : request.POST.get('TipoInvestimento')
    }
    return render(request, 'investimentos/investimento_registrado.html' , investimento)

def investimentos(request):
    dados={
        'dados' : Investimento.objects.all()
    }
    return render(request , 'investimentos/investimentos.html' , context = dados)

@login_required
def detalhes(request , investimento_id):
    dados = {
        'dados' : Investimento.objects.get(pk=investimento_id)
    }
    return render(request , 'investimentos/detalhes.html' , context = dados)

@login_required
def novo_investimento(request):
    if request.method == 'POST':
        investimento_forms = InvestimentoForm(request.POST)
        if investimento_forms.is_valid():
            investimento_forms.save()
        return redirect('investimentos')
    else:
        investimento_forms = InvestimentoForm()
        formulario = {
            'formulario' : investimento_forms
        }
    return render(request , 'investimentos/novo_investimentos.html' , context = formulario)


@login_required
def editar(request , investimento_id):
    investimento = Investimento.objects.get(pk=investimento_id)
    formulario = InvestimentoForm(instance = investimento)
    if request.method =='GET':
        return render(request , 'investimentos/novo_investimentos.html' , {'formulario': formulario})
    else:
       formulario = InvestimentoForm(request.POST , instance=investimento)
       if formulario.is_valid():
            formulario.save()
            return redirect('investimentos')


@login_required
def excluir(request , investimento_id):
    investimento = Investimento.objects.get(pk=investimento_id)
    if request.method == 'POST':
        investimento.delete()
        return redirect('investimentos')
    return render(request , 'investimentos/confirmar_exclusao.html' , {'item' : investimento})    
    
        