from django.shortcuts import render

# Create your views here.

from django.shortcuts import render, redirect, get_object_or_404

from .models import AssetRequest
from .forms import AssetRequestForm


def asset_list(request):

    assets = AssetRequest.objects.all()

    return render(
        request,
        "assets/asset_list.html",
        {"assets": assets},
    )


def asset_request(request):

    if request.method == "POST":

        form = AssetRequestForm(request.POST)

        if form.is_valid():

            form.save()

            return redirect("asset_list")

    else:

        form = AssetRequestForm()

    return render(
        request,
        "assets/asset_request.html",
        {"form": form},
    )


def approve_asset(request, id):

    asset = get_object_or_404(
        AssetRequest,
        id=id,
    )

    asset.status = "Approved"

    asset.save()

    return redirect("asset_list")


def reject_asset(request, id):

    asset = get_object_or_404(
        AssetRequest,
        id=id,
    )

    asset.status = "Rejected"

    asset.save()

    return redirect("asset_list") 
