from django.shortcuts import render, redirect, get_object_or_404

from rest_framework.decorators import api_view
from rest_framework.response import Response

from .models import Ticket
from .serializers import TicketSerializer
from ml.predict import predict_category, predict_priority


def dashboard(request):
    tickets = Ticket.objects.all().order_by("-created_at")
    search = request.GET.get("search")
    status = request.GET.get("status")

    if search:
        tickets = tickets.filter(title__icontains=search)
    if status:
        tickets = tickets.filter(status=status)

    context = {
        "tickets": tickets,
        "total": Ticket.objects.count(),
        "open_count": Ticket.objects.filter(status="Open").count(),
        "progress_count": Ticket.objects.filter(status="In Progress").count(),
        "resolved_count": Ticket.objects.filter(status="Resolved").count(),

        "network": Ticket.objects.filter(category="Network").count(),
        "hardware": Ticket.objects.filter(category="Hardware").count(),
        "software": Ticket.objects.filter(category="Software").count(),
        "access": Ticket.objects.filter(category="Access").count(),

        "low": Ticket.objects.filter(priority="Low").count(),
        "medium": Ticket.objects.filter(priority="Medium").count(),
        "high": Ticket.objects.filter(priority="High").count(),
        "critical": Ticket.objects.filter(priority="Critical").count(),
    }

    return render(request, "ticket/dashboard.html", context)

def create_ticket(request):
    if request.method == "POST":

        title = request.POST.get("title")
        description = request.POST.get("description")
        technician = request.POST.get("technician")

        category = predict_category(description)
        priority = predict_priority(description)

        Ticket.objects.create(
            title=title,
            description=description,
            category=category,
            priority=priority,
            technician=technician)

        return redirect("dashboard")
    
    return render(request, "ticket/create_ticket.html")


def ticket_detail(request, ticket_id):
    ticket = get_object_or_404(Ticket, id=ticket_id)
    return render(request,"ticket/ticket_detail.html",{"ticket": ticket})


def update_ticket(request, ticket_id):
    ticket = get_object_or_404(Ticket, id=ticket_id)

    if request.method == "POST":
        ticket.status = request.POST.get("status")
        ticket.technician = request.POST.get("technician")
        ticket.save()

    return redirect("ticket_detail", ticket_id=ticket.id)


@api_view(["GET", "POST"])
def ticket_api(request):

    if request.method == "GET":
        tickets = Ticket.objects.all()
        serializer = TicketSerializer(tickets,many=True)

        return Response(serializer.data)
    serializer = TicketSerializer(data=request.data)

    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)

    return Response(serializer.errors,status=400)