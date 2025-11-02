from django.shortcuts import render, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Room, RoomAllocation

@login_required
def room_list(request):
    """Display list of all rooms."""
    rooms = Room.objects.all()
    context = {
        'rooms': rooms,
        'title': 'Room Management'
    }
    return render(request, 'rooms/room_list.html', context)

@login_required
def room_detail(request, room_id):
    """Display details of a specific room."""
    room = get_object_or_404(Room, id=room_id)
    allocations = RoomAllocation.objects.filter(room=room, is_active=True)
    context = {
        'room': room,
        'allocations': allocations,
        'title': f'Room Details - {room.room_number}'
    }
    return render(request, 'rooms/room_detail.html', context)
