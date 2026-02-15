from django.http import HttpResponse
from .models import TextRecord

def add_record(request):
    TextRecord.objects.create(
        content="Hello, this is a saved text record"
    )
    return HttpResponse("Record added successfully!")

def show_records(request):
    records = TextRecord.objects.all()

    output = ""
    for r in records:
        output += r.content + "<br>"

    return HttpResponse(output)
