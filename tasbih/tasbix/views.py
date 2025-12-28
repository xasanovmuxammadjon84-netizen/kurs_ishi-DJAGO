from django.shortcuts import render, redirect
from .models import Counter

def home(request):
    # Ma'lumotlar bazasidan tasbihni olamiz yoki birinchi marta bo'lsa yaratamiz
    obj, created = Counter.objects.get_or_create(id=1, defaults={'title': 'Tasbih', 'count': 0})
    
    context = {
        'tasbih': obj
    }
    return render(request, 'home.html', context)

def increment(request):
    # Sanoqni 1 taga oshirish funksiyasi
    obj = Counter.objects.get(id=1)
    obj.count += 1
    obj.save()
    return redirect('home')

def reset(request):
    # Sanoqni nolga tushirish funksiyasi
    obj = Counter.objects.get(id=1)
    obj.count = 0
    obj.save()
    return redirect('home')