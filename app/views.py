from django.shortcuts import render
from .auth import authentication 
from django.shortcuts import render,redirect, get_object_or_404
from django.contrib.auth import authenticate, login,logout
from django.contrib import messages
from django.contrib.auth.models import User
from .models import * 
from django.contrib import messages
from django.core.mail import send_mail
# Create your views here.
def index(request):
    return render(request, 'index.html')

from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.models import User

def register(request):
    if request.method == "POST":
        fname = request.POST.get('fname')
        lname = request.POST.get('lname')
        username = request.POST.get('username')
        password = request.POST.get('password')
        confirm_password = request.POST.get('repassword')
        phone = request.POST.get('phone')

        # Check if passwords match
        if password != confirm_password:
            messages.error(request, "Passwords do not match!")
            return redirect("register")

        # Check if username (email) already exists
        if User.objects.filter(username=username).exists():
            messages.error(request, "User already exists!")
            return redirect("register")

        # Create new user
        user = User.objects.create_user(
            username=username,
            password=password,
            first_name=fname,
            last_name=lname,
            email=username
        )
        
        customer = Customer(
            fname=fname,
            lname=lname,
            username=username,
            password=password,
            repassword=confirm_password,
            phone=phone
        )
        customer.save()

        user.save()
        messages.success(request, "Registration successful! Please log in.")
        return redirect("log_in")

    return render(request, 'register.html')



def log_in(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            messages.success(request, "Login Successfully")
            return redirect("dashboard")  # Redirect to a dashboard or home page after login
        else:
            messages.error(request, "Invalid username or password!")
            return redirect("log_in")

    return render(request, 'log_in.html')


def admin_login(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')

        if username == 'admin@gmail.com' and password == 'admin@123':
            admin_user, created = User.objects.get_or_create(username='admin@gmail.com', email='admin@gmail.com')
            admin_user.set_password('admin@123')
            admin_user.save()

            user = authenticate(request, username=username, password=password)

            if user is not None:
                login(request, user)
                messages.success(request, "Log In Successful...!")
                return redirect("admin_dashboard")
            else:
                messages.error(request, "Invalid User...!")
                return redirect("admin_login.html")
        else:
            messages.error(request, "Invalid User...!")
            return redirect("admin_login.html")

    return render(request, "admin_login.html", {'action': 'admin_login'})




def dashboard(request):
    
    all_events = Event.objects.all()
    booking = Booking.objects.filter(user=request.user)

    context = {
        'all_events': all_events,
        'booking': booking
    }
    return render(request, 'dashboard.html' , context)

def admin_dashboard(request):
    if request.method == "POST":
        poster = request.FILES.get('event_poster')
        title = request.POST.get('event_title')
        description = request.POST.get('event_dec')
        category = request.POST.get('event_category')
        date = request.POST.get('event_date')
        time = request.POST.get('event_time')
        venue = request.POST.get('event_venue')
        organizer = request.POST.get('organizer_name')
        tickets = request.POST.get('ticket_quantity')
        price = request.POST.get('ticket_price')
        payment = request.FILES.get('payment_qr')
        
        # New event 
        event_data = Event.objects.create(
            poster=poster,
            title=title,
            description=description,
            category=category,
            date=date,
            time=time,
            venue=venue,
            organizer=organizer,
            tickets=tickets,
            price=price,
            payment=payment
        )
        event_data.save()
        messages.success(request, "Event Added Successfully...!")

    # Fetch all events to display in table
    events = Event.objects.all()
    booking = Booking.objects.all()
    
    context = {
        'events': events,
        'booking': booking
    }

    return render(request, 'admin_dashboard.html',context)


def log_out(request):
    logout(request)
    messages.success(request, "Logged out successfully.")
    return redirect("/")



def show_event(request, event_id):
    event = get_object_or_404(Event, id=event_id)
    context = {
        'event': event
    }
    return render(request, 'show_event.html', context)

def buy_ticket(request, event_id):
    event = get_object_or_404(Event, id=event_id)

    if request.method == "POST":
        buyer_name = request.POST.get("buyer_name")
        mobile_number = request.POST.get("mobile_number")
        ticket_count = int(request.POST.get("ticket_count"))
        payment_slip = request.FILES.get("payment_slip")

        # 👇 Tickets कमी असल्यास error
        if ticket_count > event.tickets:
            messages.error(request, "Not enough tickets available!")
            return redirect('show_event', event_id=event.id)

        # 👇 Automatically amount calculate करा
        amount = ticket_count * event.price

        # 👇 Remaining tickets कमी करणे
        event.tickets -= ticket_count
        event.save()

        # 👇 Booking save करा
        Booking.objects.create(
            user=request.user,
            event=event,
            purchaser_name=buyer_name,
            mobile_number=mobile_number,
            tickets_booked=ticket_count,
            amount=amount,
            payment_slip=payment_slip,
        )

        # 👇 EMAIL PART ADD HERE
        try:
            subject = f"Your {event.title} tickets are confirmed!"
            message = f"""
Hello {buyer_name},

You have successfully booked {ticket_count} ticket(s) for {event.title}.

📅 Date: {event.date}
⏰ Time: {event.time}
📍 Venue: {event.venue}
💰 Total Amount: ₹{amount}

We look forward to your participation.

Thank you,
{event.organizer} Team
"""
            recipient_list = [request.user.email]  # Logged-in user's email
            send_mail(subject, message, None, recipient_list)
        except Exception as e:
            messages.warning(request, f"Booking done, but email could not be sent: {e}")

        messages.success(request, "Event Booked Successfully!")
        return redirect('dashboard')

    return redirect('dashboard')



# --- DELETE FUNCTION ---
def delete_event(request, event_id):
    event = get_object_or_404(Event, id=event_id) # Event shodha
    event.delete() # Delete kara
    messages.success(request, "Event deleted successfully!")
    return redirect('admin_dashboard') # 'all_events' la tumchya page chya URL name ne replace kara

# --- UPDATE FUNCTION ---
def update_event(request, event_id):
    if request.method == "POST":
        event = get_object_or_404(Event, id=event_id)
        
        # Form madhun aalela data ghenar
        event.title = request.POST.get('title')
        event.description = request.POST.get('description')
        event.category = request.POST.get('category')
        event.date = request.POST.get('date')
        # Time format kadhi kadhi error deto, jar error aala tar check kara
        event.time = request.POST.get('time') 
        event.venue = request.POST.get('venue')
        event.organizer = request.POST.get('organizer')
        event.tickets = request.POST.get('tickets')
        event.price = request.POST.get('price')

        event.save() # Database madhe save kara
        messages.success(request, "Event updated successfully!")
        
        return redirect('admin_dashboard') # Redirect to list page
    
    
    