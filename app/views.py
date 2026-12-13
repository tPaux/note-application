from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.views.decorators.csrf import csrf_exempt # needed to disable csrf
from django.contrib.auth.decorators import login_required
from .models import Note
from django.contrib.auth.forms import UserCreationForm
from django.shortcuts import get_object_or_404
from django.db import connection # this is needed for writing direct SQL queries in the code to make a SQL injection possible
from django.utils.safestring import mark_safe

def register(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect("login")
    else:
        form = UserCreationForm()

    return render(request, "registration/register.html", {"form": form})

@login_required
@csrf_exempt # needed to disable csrf from the notes form
def home(request):
    if request.method == "POST":
        topic = request.POST.get("topic")
        content = request.POST.get("content")

        if topic and content:
            Note.objects.create(
                user=request.user,
                topic=topic,
                content=content
            )

        return redirect("home")

    notes = Note.objects.filter(user=request.user)

    return render(request, "home.html", {"notes": notes})

@login_required
def view_note(request, note_id):
    note = get_object_or_404(Note, id=note_id) # here should be "note = get_object_or_404(Note, id=note_id, user=request.user)" to make the function check for the right user and fix the broken access control bug

    note.content = mark_safe(note.content) # this is a vulnerability allowing cross-site scripting. This loop should be removed to make the applicaiton safer.
    return render(request, "view_note.html", {"note": note})

# @login_required
# def search_notes(request):
#     query = request.GET.get("query", "")
#
#     notes = Note.objects.filter(
#         user=request.user,
#         topic__icontains=query
#     )
#
#     return render(request, "search.html", {
#         "notes": notes,
#         "query": query
#     }) # this would be a safe execution for the search funcionality. No import "from django.db import connection" needed for this one. The following function is unsafe:

@login_required
def search_notes(request):
    query = request.GET.get("query", "")

    sql = f"SELECT id, topic, content FROM app_note WHERE topic LIKE '%{query}%'" # This is where the input is written directly to SQL-search making the search function unsafe. An example of a safer function above.

    # another fix for SQL injection:
    # sql = f"SELECT * FROM app_note WHERE topic LIKE %s"

    with connection.cursor() as cursor:
        cursor.execute(sql)
        # cursor.execute(sql, [f"%{query}%"])
        notes = cursor.fetchall()

    return render(request, "search.html", {
        "notes": notes,
        "query": query
    })
