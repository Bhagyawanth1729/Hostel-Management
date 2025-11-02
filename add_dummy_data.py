#!/usr/bin/env python
import os
import sys
import django
from datetime import date, datetime, timedelta
from decimal import Decimal

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'hostel_management.settings')
django.setup()

from django.contrib.auth.models import User
from accounts.models import Student
from rooms.models import Room, RoomAllocation
from complaints.models import Complaint, ComplaintResponse
from leave_applications.models import LeaveApplication

def create_dummy_data():
    print("Creating dummy data...")
    
    # Create Users and Students
    users_data = [
        {'username': 'john_doe', 'email': 'john@example.com', 'first_name': 'John', 'last_name': 'Doe'},
        {'username': 'jane_smith', 'email': 'jane@example.com', 'first_name': 'Jane', 'last_name': 'Smith'},
        {'username': 'mike_wilson', 'email': 'mike@example.com', 'first_name': 'Mike', 'last_name': 'Wilson'},
        {'username': 'sarah_jones', 'email': 'sarah@example.com', 'first_name': 'Sarah', 'last_name': 'Jones'},
        {'username': 'alex_brown', 'email': 'alex@example.com', 'first_name': 'Alex', 'last_name': 'Brown'},
        {'username': 'emma_davis', 'email': 'emma@example.com', 'first_name': 'Emma', 'last_name': 'Davis'},
    ]
    
    students_data = [
        {'student_id': 'STU001', 'phone_number': '+1234567890', 'emergency_contact': 'John Doe Sr.', 'emergency_phone': '+1234567891', 'address': '123 Main St, City', 'date_of_birth': date(2000, 1, 15), 'enrollment_date': date(2023, 9, 1)},
        {'student_id': 'STU002', 'phone_number': '+1234567892', 'emergency_contact': 'Jane Smith Sr.', 'emergency_phone': '+1234567893', 'address': '456 Oak Ave, City', 'date_of_birth': date(2001, 3, 22), 'enrollment_date': date(2023, 9, 1)},
        {'student_id': 'STU003', 'phone_number': '+1234567894', 'emergency_contact': 'Mike Wilson Sr.', 'emergency_phone': '+1234567895', 'address': '789 Pine St, City', 'date_of_birth': date(1999, 7, 10), 'enrollment_date': date(2023, 9, 1)},
        {'student_id': 'STU004', 'phone_number': '+1234567896', 'emergency_contact': 'Sarah Jones Sr.', 'emergency_phone': '+1234567897', 'address': '321 Elm St, City', 'date_of_birth': date(2000, 11, 5), 'enrollment_date': date(2023, 9, 1)},
        {'student_id': 'STU005', 'phone_number': '+1234567898', 'emergency_contact': 'Alex Brown Sr.', 'emergency_phone': '+1234567899', 'address': '654 Maple Ave, City', 'date_of_birth': date(2001, 4, 18), 'enrollment_date': date(2023, 9, 1)},
        {'student_id': 'STU006', 'phone_number': '+1234567800', 'emergency_contact': 'Emma Davis Sr.', 'emergency_phone': '+1234567801', 'address': '987 Cedar St, City', 'date_of_birth': date(2000, 8, 30), 'enrollment_date': date(2023, 9, 1)},
    ]
    
    # Create users and students
    students = []
    for i, (user_data, student_data) in enumerate(zip(users_data, students_data)):
        user, created = User.objects.get_or_create(
            username=user_data['username'],
            defaults={
                'email': user_data['email'],
                'first_name': user_data['first_name'],
                'last_name': user_data['last_name'],
                'is_staff': False,
                'is_active': True
            }
        )
        if created:
            user.set_password('password123')
            user.save()
        
        student, created = Student.objects.get_or_create(
            user=user,
            defaults=student_data
        )
        students.append(student)
        print(f"Created student: {student}")
    
    # Create Rooms
    rooms_data = [
        {'room_number': '101', 'room_type': 'single', 'floor': 1, 'capacity': 1, 'monthly_rent': Decimal('500.00'), 'description': 'Single occupancy room with private bathroom'},
        {'room_number': '102', 'room_type': 'single', 'floor': 1, 'capacity': 1, 'monthly_rent': Decimal('500.00'), 'description': 'Single occupancy room with private bathroom'},
        {'room_number': '201', 'room_type': 'double', 'floor': 2, 'capacity': 2, 'monthly_rent': Decimal('800.00'), 'description': 'Double occupancy room with shared bathroom'},
        {'room_number': '202', 'room_type': 'double', 'floor': 2, 'capacity': 2, 'monthly_rent': Decimal('800.00'), 'description': 'Double occupancy room with shared bathroom'},
        {'room_number': '301', 'room_type': 'triple', 'floor': 3, 'capacity': 3, 'monthly_rent': Decimal('1200.00'), 'description': 'Triple occupancy room with shared bathroom'},
        {'room_number': '302', 'room_type': 'triple', 'floor': 3, 'capacity': 3, 'monthly_rent': Decimal('1200.00'), 'description': 'Triple occupancy room with shared bathroom'},
    ]
    
    rooms = []
    for room_data in rooms_data:
        room, created = Room.objects.get_or_create(
            room_number=room_data['room_number'],
            defaults=room_data
        )
        rooms.append(room)
        print(f"Created room: {room}")
    
    # Create Room Allocations
    allocations_data = [
        {'student': students[0], 'room': rooms[0], 'allocation_date': date(2023, 9, 1)},
        {'student': students[1], 'room': rooms[1], 'allocation_date': date(2023, 9, 1)},
        {'student': students[2], 'room': rooms[2], 'allocation_date': date(2023, 9, 1)},
        {'student': students[3], 'room': rooms[2], 'allocation_date': date(2023, 9, 1)},
        {'student': students[4], 'room': rooms[4], 'allocation_date': date(2023, 9, 1)},
        {'student': students[5], 'room': rooms[4], 'allocation_date': date(2023, 9, 1)},
    ]
    
    for allocation_data in allocations_data:
        allocation, created = RoomAllocation.objects.get_or_create(
            student=allocation_data['student'],
            room=allocation_data['room'],
            defaults=allocation_data
        )
        if created:
            # Update room occupancy
            room = allocation_data['room']
            room.current_occupancy += 1
            if room.current_occupancy >= room.capacity:
                room.is_available = False
            room.save()
        print(f"Created allocation: {allocation}")
    
    # Create Complaints
    complaints_data = [
        {'student': students[0], 'title': 'Broken Window', 'description': 'Window in room 101 is broken and needs repair', 'category': 'Maintenance', 'priority': 'medium', 'status': 'pending'},
        {'student': students[1], 'title': 'Noisy Neighbors', 'description': 'Loud music from adjacent room during study hours', 'category': 'Noise', 'priority': 'high', 'status': 'in_progress'},
        {'student': students[2], 'title': 'WiFi Issues', 'description': 'Internet connection is very slow in room 201', 'category': 'Internet', 'priority': 'medium', 'status': 'resolved'},
        {'student': students[3], 'title': 'Water Leak', 'description': 'Water leaking from ceiling in room 202', 'category': 'Maintenance', 'priority': 'urgent', 'status': 'pending'},
        {'student': students[4], 'title': 'Heating Problem', 'description': 'No heating in room 301 during winter', 'category': 'HVAC', 'priority': 'high', 'status': 'pending'},
    ]
    
    for complaint_data in complaints_data:
        complaint, created = Complaint.objects.get_or_create(
            student=complaint_data['student'],
            title=complaint_data['title'],
            defaults=complaint_data
        )
        print(f"Created complaint: {complaint}")
    
    # Create Leave Applications
    leave_data = [
        {'student': students[0], 'leave_type': 'personal', 'start_date': date(2024, 1, 15), 'end_date': date(2024, 1, 20), 'reason': 'Family emergency', 'status': 'approved'},
        {'student': students[1], 'leave_type': 'sick', 'start_date': date(2024, 1, 10), 'end_date': date(2024, 1, 12), 'reason': 'Medical appointment', 'status': 'approved'},
        {'student': students[2], 'leave_type': 'vacation', 'start_date': date(2024, 2, 1), 'end_date': date(2024, 2, 7), 'reason': 'Family vacation', 'status': 'pending'},
        {'student': students[3], 'leave_type': 'emergency', 'start_date': date(2024, 1, 5), 'end_date': date(2024, 1, 8), 'reason': 'Emergency family situation', 'status': 'approved'},
        {'student': students[4], 'leave_type': 'personal', 'start_date': date(2024, 1, 25), 'end_date': date(2024, 1, 28), 'reason': 'Personal work', 'status': 'rejected'},
    ]
    
    for leave_info in leave_data:
        leave, created = LeaveApplication.objects.get_or_create(
            student=leave_info['student'],
            start_date=leave_info['start_date'],
            defaults=leave_info
        )
        print(f"Created leave application: {leave}")
    
    print("\n✅ Dummy data created successfully!")
    print(f"Created {len(students)} students")
    print(f"Created {len(rooms)} rooms")
    print(f"Created {len(allocations_data)} room allocations")
    print(f"Created {len(complaints_data)} complaints")
    print(f"Created {len(leave_data)} leave applications")

if __name__ == "__main__":
    create_dummy_data()
