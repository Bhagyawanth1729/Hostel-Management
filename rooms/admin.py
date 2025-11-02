from django.contrib import admin
from .models import Room, RoomAllocation
from hostel_management.admin import admin_site

class RoomAdmin(admin.ModelAdmin):
    list_display = ('room_number', 'room_type', 'floor', 'capacity', 'current_occupancy', 'is_available', 'monthly_rent')
    list_filter = ('room_type', 'floor', 'is_available')
    search_fields = ('room_number', 'description')

class RoomAllocationAdmin(admin.ModelAdmin):
    list_display = ('student', 'room', 'allocation_date', 'deallocation_date', 'is_active')
    list_filter = ('is_active', 'allocation_date', 'room__room_type')
    search_fields = ('student__user__first_name', 'student__user__last_name', 'room__room_number')

# Register with both default admin and custom admin site
admin.site.register(Room, RoomAdmin)
admin.site.register(RoomAllocation, RoomAllocationAdmin)
admin_site.register(Room, RoomAdmin)
admin_site.register(RoomAllocation, RoomAllocationAdmin)
