from django.shortcuts import render, get_object_or_404, redirect
from django.urls import reverse
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views import View
from .models import Order, OrderItem


def thanks(request, order_id=None):
    order_id = order_id or request.GET.get("order")
    customer_order = None
    if order_id:
        customer_order = get_object_or_404(Order, id=order_id)
    return render(request, "thanks.html", {"customer_order": customer_order, "order_id": order_id})


class OrderHistory(LoginRequiredMixin, View):
    def get(self, request):
        email = str(request.user.email)
        order_details = Order.objects.filter(emailAddress=email)
        return render(request, "orders_list.html", {"order_details": order_details})


class OrderDetail(LoginRequiredMixin, View):
    def get(self, request, order_id):
        email = str(request.user.email)
        order = get_object_or_404(Order, id=order_id, emailAddress=email)
        order_items = OrderItem.objects.filter(order=order)
        return render(request, "order_detail.html", {"order": order, "order_items": order_items})


class CancelOrder(LoginRequiredMixin, View):
    def post(self, request, order_id):
        email = str(request.user.email)
        order = get_object_or_404(Order, id=order_id, emailAddress=email)
        order.delete()
        return redirect(reverse("order:order_cancelled") + f"?order={order_id}")


def order_cancelled(request):
    order_id = request.GET.get("order")
    return render(request, "order_cancelled.html", {"order_id": order_id})
