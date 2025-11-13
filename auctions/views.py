from decimal import Decimal, InvalidOperation
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.db import IntegrityError
from django.http import HttpResponseRedirect
from django.shortcuts import render, get_object_or_404
from django.urls import reverse

from .models import User, Listing, Bid, Comment, Category
from .forms import ListingForm

def index(request):
    listings = Listing.objects.filter(active=True)
    return render(request, "auctions/index.html", {
        "listings": listings
    })

def login_view(request):
    if request.method == "POST":
        username = request.POST["username"]
        password = request.POST["password"]
        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return HttpResponseRedirect(reverse("index"))
        else:
            return render(request, "auctions/login.html", {
                "message": "Invalid username and/or password."
            })
    else:
        return render(request, "auctions/login.html")

def logout_view(request):
    logout(request)
    return HttpResponseRedirect(reverse("index"))

def register(request):
    if request.method == "POST":
        username = request.POST["username"]
        email = request.POST["email"]

        password = request.POST["password"]
        confirmation = request.POST["confirmation"]
        if password != confirmation:
            return render(request, "auctions/register.html", {
                "message": "Passwords must match."
            })

        try:
            user = User.objects.create_user(username, email, password)
            user.save()
        except IntegrityError:
            return render(request, "auctions/register.html", {
                "message": "Username already taken."
            })
        login(request, user)
        return HttpResponseRedirect(reverse("index"))
    else:
        return render(request, "auctions/register.html")

@login_required
def create_listing(request):
    if request.method == "POST":
        form = ListingForm(request.POST, request.FILES)
        if form.is_valid():
            listing = form.save(commit=False)
            listing.owner = request.user
            listing.current_price = listing.starting_bid

            if request.FILES.get("image_file"):
                listing.image_url = ""
            elif request.POST.get("image_url"):
                listing.image_file = None

            listing.save()
            return HttpResponseRedirect(reverse("index"))
    else:
        form = ListingForm()

    return render(request, "auctions/create_listing.html", {
        "form": form
    })


def listing_detail(request, listing_id):
    listing = get_object_or_404(Listing, pk=listing_id)
    user = request.user
    is_owner = user == listing.owner
    in_watchlist = user.is_authenticated and listing in user.watchlist.all()
    comments = Comment.objects.filter(listing=listing)

    if request.method == "POST":
        if "place_bid" in request.POST:
            bid_amount = float(request.POST["bid_amount"])
            if bid_amount > listing.current_price:
                bid = Bid(user=user, listing=listing, amount=bid_amount)
                bid.save()
                listing.current_price = bid_amount
                listing.save()
                return render(request, "auctions/listing_detail.html", {
                    "listing": listing,
                    "message": "Successfully bid!",
                    "in_watchlist": in_watchlist,
                    "is_owner": is_owner,
                    "comments": comments
                })
            else:
                return render(request, "auctions/listing_detail.html", {
                    "listing": listing,
                    "message": "Bid must be higher than current price.",
                    "in_watchlist": in_watchlist,
                    "is_owner": is_owner,
                    "comments": comments
                })
        elif "add_comment" in request.POST:
            comment_text = request.POST["comment"]
            comment = Comment(user=user, listing=listing, text=comment_text)
            comment.save()
        elif "close_auction" in request.POST and is_owner:
            listing.active = False
            listing.save()
        elif "add_watchlist" in request.POST:
            user.watchlist.add(listing)
        elif "remove_watchlist" in request.POST:
            user.watchlist.remove(listing)

        return HttpResponseRedirect(reverse("listing_detail", args=(listing_id,)))

    return render(request, "auctions/listing_detail.html", {
        "listing": listing,
        "in_watchlist": in_watchlist,
        "is_owner": is_owner,
        "comments": comments
    })

@login_required
def watchlist_view(request):
    user = request.user
    watchlist_items = user.watchlist.all()
    return render(request, "auctions/watchlist.html", {
        "watchlist_items": watchlist_items
    })

def categories_view(request):
    categories = Category.objects.all()
    return render(request, "auctions/categories.html", {
        "categories": categories
    })

def category_listings(request, category_name):
    category = get_object_or_404(Category, name=category_name)
    listings = Listing.objects.filter(category=category, active=True)
    return render(request, "auctions/category_listings.html", {
        "category": category,
        "listings": listings
    })
