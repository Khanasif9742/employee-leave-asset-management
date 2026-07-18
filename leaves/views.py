# Create your views here.
from django.shortcuts import render, redirect
from .forms import LeaveForm
from .models import Leave
from django.shortcuts import get_object_or_404


def apply_leave(request):

    if request.method == 'POST':
        form = LeaveForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('leave_list')

    else:
        form = LeaveForm()

    return render(
        request,
        'leaves/apply_leave.html',
        {'form': form}
    )


# def leave_list(request):

#     leaves = Leave.objects.all()

#     return render(request,'leaves/leave_list.html',{'leaves': leaves})

def leave_list(request):

    leaves = Leave.objects.all()

    status = request.GET.get("status")

    if status:
        leaves = leaves.filter(status=status)

    start_date = request.GET.get("start_date")

    if start_date:
        leaves = leaves.filter(start_date=start_date)

    return render(
        request,
        "leaves/leave_list.html",
        {
            "leaves": leaves
        }
    )


def approve_leave(request, id):
    leave = get_object_or_404(Leave, id=id)
    leave.status = "Approved"
    leave.save()
    return redirect("leave_list")


def reject_leave(request, id):
    leave = get_object_or_404(Leave, id=id)
    leave.status = "Rejected"
    leave.save()
    return redirect("leave_list")