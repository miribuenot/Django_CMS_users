from django.http import HttpResponse, Http404
from django.views.decorators.csrf import csrf_exempt
from .models import Contenido

def favicon(request):
    img = open('cmsPut/static/favicon.png', "rb")
    ans = img.read()
    img.close()
    return HttpResponse(ans, content_type="image/png")


@csrf_exempt
def get_content(request, llave):
    if request.method == "PUT":
        valor = request.body.decode('utf-8')

        try:
            obj = Contenido.objects.get(clave=llave)
            obj.valor = valor
            obj.save()
        except Contenido.DoesNotExist:
            Contenido.objects.create(clave=llave, valor=valor)

        return HttpResponse("Operación completada")

    try:
        respuesta = Contenido.objects.get(clave=llave).valor
    except Contenido.DoesNotExist:
        raise Http404("No existe contenido para la clave %s" % llave)
    return HttpResponse(respuesta)