import json

from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
from django.views.decorators.csrf import csrf_exempt

from .models import Filme


def filme_para_dict(filme):
    return {
        "id": filme.id,
        "titulo": filme.titulo,
        "diretor": filme.diretor,
        "ano": filme.ano,
        "assistido": filme.assistido,
    }


@csrf_exempt
def filmes(request):
    if request.method == "GET":
        lista = []
        for filme in Filme.objects.all().order_by("titulo"):
            lista.append(filme_para_dict(filme))
        return JsonResponse({"filmes": lista})

    if request.method == "POST":
        try:
            dados = json.loads(request.body)
        except json.JSONDecodeError:
            return JsonResponse({"erro": "JSON inválido."}, status=400)

        for campo in ["titulo", "diretor", "ano"]:
            if not dados.get(campo):
                return JsonResponse(
                    {"erro": f"O campo {campo} é obrigatório."}, status=400
                )

        try:
            ano = int(dados["ano"])
        except (ValueError, TypeError):
            return JsonResponse(
                {"erro": "O campo ano deve ser um número inteiro."}, status=400
            )

        filme = Filme.objects.create(
            titulo=dados["titulo"],
            diretor=dados["diretor"],
            ano=ano,
            assistido=bool(dados.get("assistido", False)),
        )
        return JsonResponse(filme_para_dict(filme), status=201)

    return JsonResponse({"erro": "Método não permitido."}, status=405)


@csrf_exempt
def filme_detalhe(request, id):
    try:
        filme = Filme.objects.get(id=id)
    except Filme.DoesNotExist:
        return JsonResponse({"erro": "Filme não encontrado."}, status=404)

    if request.method == "GET":
        return JsonResponse(filme_para_dict(filme))

    if request.method == "PUT":
        try:
            dados = json.loads(request.body)
        except json.JSONDecodeError:
            return JsonResponse({"erro": "JSON inválido."}, status=400)

        if "ano" in dados:
            try:
                filme.ano = int(dados["ano"])
            except (ValueError, TypeError):
                return JsonResponse(
                    {"erro": "O campo ano deve ser um número inteiro."}, status=400
                )

        filme.titulo = dados.get("titulo", filme.titulo)
        filme.diretor = dados.get("diretor", filme.diretor)
        filme.assistido = dados.get("assistido", filme.assistido)
        filme.save()
        return JsonResponse(filme_para_dict(filme))

    if request.method == "DELETE":
        filme.delete()
        return HttpResponse(status=204)

    return JsonResponse({"erro": "Método não permitido."}, status=405)


def pagina(request):
    return render(request, "filmes/index.html")
