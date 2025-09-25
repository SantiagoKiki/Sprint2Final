from django.http import JsonResponse
from django.utils.timezone import now
from datetime import timedelta
from django.db.models import Sum
from .models import Pedido
from django.http import HttpResponse


def despachar_pedido(request, pedido_id):
    try:
        pedido = Pedido.objects.get(id=pedido_id)
        ok = pedido.despachar()
        if ok:
            return JsonResponse({"status": "ok", "mensaje": "Inventario actualizado"}, status=200)
        else:
            return JsonResponse({"status": "error", "mensaje": "Stock insuficiente"}, status=400)
    except Pedido.DoesNotExist:
        return JsonResponse({"status": "error", "mensaje": "Pedido no existe"}, status=404)

def reporte_populares(request):
    fecha_limite = now() - timedelta(days=90)
    data = (Pedido.objects
            .filter(fecha__gte=fecha_limite)
            .values('producto__nombre')
            .annotate(total=Sum('cantidad'))
            .order_by('-total')[:10])
    return JsonResponse(list(data), safe=False)

def lista_pedidos(request):
    return HttpResponse("Aquí irá el listado de pedidos")
