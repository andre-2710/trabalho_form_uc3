from datetime import datetime

from django.core.exceptions import ValidationError
from django.core.validators import validate_email

from django.http import HttpResponse
from django.shortcuts import render

from pages.forms import ContatoForm


def home(request):
    """
    Essa função é uma 'view'.
    Pense nela como o atendente da sua empresa.
    alguém faz um pedido (request) e ela devolve uma resposta (response).
    """
    hora_atual = datetime.now().hour

    if hora_atual < 12:
        saudacao = "Bom dia!"
    else:
        saudacao = "Boa tarde!"

    contexto = {
        "mensagem": f"{saudacao}! São {datetime.now().strftime("%H:%M")}. Servidor ligado e respondendo. Parabéns, você colocou um back-end no ar.",
        "nome_aluno": "User",
        "curso": "Programador Fullstack Python."
    }

    return render(request, 'pages/home.html', contexto)


def contato(request):  # Verifica o tipo de requisição do usuário
    if request.method == "POST": # A requisição é POST → significa que o usuário enviou o formulário
        # Criamos um formulário preenchido com os dados enviados
        form = ContatoForm(request.POST) # Cria um formulário com os dados do POST

        # Valida os dados do formulário
        # Aqui o Django roda todas as validações automáticas e personalizadas:
        # - campos obrigatórios
        # - tipos de dados (EmailField)
        # - min_length
        # - clean_nome (nome completo)
        # - clean_mensagem (mínimo de 5 palavras)
        if form.is_valid(): # form.is_valid() retorna True se tudo estiver correto
            # Se for válido, podemos acessar os dados validados com segurança
            nome = form.cleaned_data['nome'] #eu: form.cleaned_data é um dicionario que armazena os dados validados.
            email = form.cleaned_data['email']
            mensagem = form.cleaned_data['mensagem']   # Armazena os dados validados no dicionario

            # persistir os dados na base..

            return render(request, 'pages/contato_resultado.html', {
                "nome": nome
            })  # Renderiza a página de sucesso, passando o nome do usuário
    else: # A requisição é GET → o usuário apenas acessou a página
        # Criamos um formulário vazio para o usuário preencher
        form = ContatoForm() # Cria um formulário vazio

    return render(request, 'pages/contato.html', { 'form': form })  # Renderiza a página de contato, enviando o formulário (vazio ou com erros)

def saudacao(request, nome, idade):

    return HttpResponse(
        f"<h1>Olá, {nome} - {idade}! Bem-vindo(a) ao Senac!</h1>"
    )


def sobre(request):
    return render(request, 'pages/sobre.html')


def ajuda(request):
    return render(request, 'pages/ajuda.html')