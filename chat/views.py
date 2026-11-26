import json
from datetime import date

from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required, user_passes_test
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from django.contrib import messages
from django.contrib.auth.models import User
from django.contrib.auth import logout

from .models import Conversation, Message, DailyMessageCount, WhatsAppSettings, EcommerceSettings
from .services import get_ai_response, get_messages_left, increment_message_count

DAILY_LIMIT = 100


def home(request):
    return render(request, 'home.html')


def login_page(request):
    if request.user.is_authenticated:
        return redirect('/chat/')
    return render(request, 'login.html')


def logout_view(request):
    logout(request)
    return redirect('/')


@login_required(login_url='/auth/login/google-oauth2/')
def chat(request):
    today = date.today()
    messages_left = get_messages_left(request.user, today)

    # Get the latest user conversation
    conversation = Conversation.objects.filter(user=request.user).first()
    previous_messages = []
    if conversation:
        previous_messages = conversation.messages.all()

    context = {
        'messages_left': messages_left,
        'previous_messages': previous_messages,
        'conversation': conversation,
    }
    return render(request, 'chat.html', context)

@require_POST
@login_required(login_url='/auth/login/google-oauth2/')
def send_message(request):
    today = date.today()

    messages_left = get_messages_left(request.user, today)

    # Stop requests after daily limit
    if messages_left <= 0:
        return JsonResponse({
            'error': 'limit_reached',
            'messages_left': 0,
            'limit_reached': True,
        })

    try:
        data = json.loads(request.body)
        user_message = data.get('message', '').strip()
    except json.JSONDecodeError:
        return JsonResponse({'error': 'Invalid request.'}, status=400)

    if not user_message:
        return JsonResponse({'error': 'Message cannot be empty.'}, status=400)

    # Create conversation if it doesn't exist
    conversation = Conversation.objects.filter(user=request.user).first()
    if not conversation:
        conversation = Conversation.objects.create(
            user=request.user,
            title=user_message[:50]
        )

    # Save user message
    Message.objects.create(
        conversation=conversation,
        sender='user',
        content=user_message,
    )

    # Send recent chat history to AI
    recent_messages = conversation.messages.order_by('-created_at')[:10]
    history = []
    for msg in reversed(list(recent_messages)):
        role = 'user' if msg.sender == 'user' else 'assistant'
        history.append({'role': role, 'content': msg.content})

    try:
        ai_response = get_ai_response(history)
    except Exception as e:
        return JsonResponse({'error': 'AI service is unavailable. Please try again.'}, status=500)

    # Save AI response
    Message.objects.create(
        conversation=conversation,
        sender='ai',
        content=ai_response,
    )

    increment_message_count(request.user, today)
    new_messages_left = get_messages_left(request.user, today)

    return JsonResponse({
        'response': ai_response,
        'messages_left': new_messages_left,
        'limit_reached': new_messages_left <= 0,
    })


@login_required(login_url='/auth/login/google-oauth2/')
def whatsapp_settings(request):
    settings_obj, created = WhatsAppSettings.objects.get_or_create(user=request.user)

    if request.method == 'POST':
        settings_obj.phone_number = request.POST.get('phone_number', '').strip()
        settings_obj.api_key = request.POST.get('api_key', '').strip()
        settings_obj.save()
        messages.success(request, 'WhatsApp settings saved successfully.')
        return redirect('/settings/whatsapp/')

    return render(request, 'settings_whatsapp.html', {'settings': settings_obj})


@login_required(login_url='/auth/login/google-oauth2/')
def ecommerce_settings(request):
    settings_obj, created = EcommerceSettings.objects.get_or_create(user=request.user)

    if request.method == 'POST':
        settings_obj.store_type = request.POST.get('store_type', '').strip()
        settings_obj.store_url = request.POST.get('store_url', '').strip()
        settings_obj.api_key = request.POST.get('api_key', '').strip()
        settings_obj.save()
        messages.success(request, 'E-commerce settings saved successfully.')
        return redirect('/settings/ecommerce/')

    return render(request, 'settings_ecommerce.html', {'settings': settings_obj})


@login_required(login_url='/auth/login/google-oauth2/')
def profile(request):
    if request.method == 'POST':
        first_name = request.POST.get('first_name', '').strip()
        last_name = request.POST.get('last_name', '').strip()
        request.user.first_name = first_name
        request.user.last_name = last_name
        request.user.save()
        messages.success(request, 'Profile updated successfully.')
        return redirect('/profile/')

    return render(request, 'profile.html')


def is_admin(user):
    return user.is_staff


@login_required(login_url='/auth/login/google-oauth2/')
@user_passes_test(is_admin, login_url='/chat/')
def admin_reports(request):
    total_users = User.objects.count()
    total_conversations = Conversation.objects.count()
    total_messages = Message.objects.count()

    today = date.today()

    # Get today's message usage
    raw_usage = DailyMessageCount.objects.filter(date=today).order_by('-count')

    today_usage = []
    for record in raw_usage:
        today_usage.append({
            'email': record.user.email,
            'count': record.count,
            'left': max(0, 100 - record.count),
        })

    context = {
        'total_users': total_users,
        'total_conversations': total_conversations,
        'total_messages': total_messages,
        'today_usage': today_usage,
    }
    return render(request, 'admin_reports.html', context)


@login_required(login_url='/auth/login/google-oauth2/')
@user_passes_test(is_admin, login_url='/chat/')
def admin_users(request):

    # Show latest registered users first
    all_users = User.objects.all().order_by('-date_joined')
    context = {'all_users': all_users}
    return render(request, 'admin_users.html', context)
