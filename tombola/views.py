from django.http import HttpRequest
from django.shortcuts import render, get_object_or_404, redirect
from .models import Tombola, User, Ticket
from .forms import UserForm, TicketForm, TombolaForm
from django.contrib.auth.decorators import login_required
from django.contrib.admin.views.decorators import staff_member_required
import random


# Display the list of tombola
def tombola_list(request):
    tombolas = Tombola.objects.all()
    return render(request, 'tombola/tombola_list.html', {'tombolas': tombolas})



# Save an user
def user_register(request):
    if request.method == 'POST':
        user_form = UserForm(request.POST)
        if user_form.is_valid():
            user_form.save()
            return redirect('tombola_list')
    else:
        user_form = UserForm()
    return render(request, 'tombola/user_register.html', {'user_form': user_form})




# Buy a ticket
def buy_ticket(request, tombola_id):
    tombola = get_object_or_404(Tombola, id=tombola_id)
    if not tombola.is_active:
        return render(request, 'tombola/error.html', {'message': 'cette tombola est fermé'})

    if request.method == 'POST':
        buy_ticket_form = TicketForm(request.POST)

        if buy_ticket_form.is_valid():
            ticket = buy_ticket_form.save(commit=False)
            ticket.owner = request.user  # connected user
            ticket.tombola = tombola  # Selected tombola
            ticket.save()
            return redirect('tombola_list')

    else:
        buy_ticket_form = TicketForm()

    return render(request, 'tombola/buy_ticket.html', {
        'buy_ticket_form': buy_ticket_form,
        'tombola': tombola
    })



# Tirage au sort
@staff_member_required
def draw_winner(request, tombola_id):
    tombola = get_object_or_404(Tombola, id=tombola_id)
    tickets = list(tombola.tickets.all())
    # Display error if no ticket
    if len(tickets) == 0:
        return render(request, 'tombola/error.html', {'message': 'Aucun ticket trouvé'})

    # Tirage of winners
    winners_tickets = random.sample(tickets, min(tombola.winners_count, len(tickets)))

    # Close the tombola
    tombola.is_active = False
    tombola.save()

    # Display the winner
    return render(request, 'tombola/winner.html', {
        'winners': winners_tickets,
        'tombola': tombola
    })



# Create a tombola
@staff_member_required
def create_tombola(request):
    if request.method == 'POST':
        create_tombola_form = TombolaForm(request.POST)
        if create_tombola_form.is_valid():
            create_tombola_form.save()
        return redirect('tombola_list')
    else:
        create_tombola_form = TombolaForm()
        return render(request, 'tombola/create_tombola.html', {
            'create_tombola_form': create_tombola_form
        })