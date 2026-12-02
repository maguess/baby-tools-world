from django.contrib import messages
from django.db.models import Avg, Count
from django.shortcuts import get_object_or_404, redirect, render
from django.http import HttpResponse, HttpRequest

from .forms import CommentForm
from .models import Category, Comment, Product


def product_list(request: HttpRequest, category_slug: str | None = None) -> HttpResponse:
    """
    Render the product listing page with category navigation and product rating
    aggregates.

    Retrieves all categories and prepares a product queryset annotated with average
    rating and total rating count. Applies category filtering when a category slug is
    provided, then renders the products template with the prepared context.

    :param request: Current HTTP request used to render the response.
    :param category_slug: Optional category slug used to restrict the product list.
    :return: Rendered HTTP response containing the product listing page.
    """
    categories = Category.objects.all()
    products = Product.objects.select_related("category").annotate(
        avg_rating=Avg("comments__rating"), total_ratings=Count("comments")
    )
    if category_slug:
        products = products.filter(category__slug=category_slug)
    return render(request, "products.html", {"categories": categories, "products": products})


def product_detail(request: HttpRequest, category_slug: str, pk: int) -> HttpResponse:
    """Render the product detail page for a matching product.
    Builds the response for a product detail request by using the supplied category
    identifier and product identifier to locate the relevant product context. The
    result is intended to present the selected product to the requester through the
    application's standard detail view rendering flow.
    :param request: Request data and context used to build the product detail
        response.
    :param category_slug: Category slug used to scope the product lookup.
    :param pk: Product primary key used to select the product.
    :return: Rendered response for the matching product detail page.
    """

    product = get_object_or_404(
        Product.objects.select_related("category").annotate(
            avg_rating=Avg("comments__rating"), total_ratings=Count("comments")
        ),
        pk=pk,
        category__slug=category_slug,
    )

    related_products = (
        Product.objects.filter(category=product.category)
        .exclude(pk=product.pk)
        .annotate(avg_rating=Avg("comments__rating"), total_ratings=Count("comments"))
        .order_by("-avg_rating", "-total_ratings", "name")[:8]
    )

    comments = product.comments.select_related("user").order_by("-created_at")

    if request.method == "POST":
        form = CommentForm(request.POST, initial={"user": request.user if request.user.is_authenticated else None})
        if form.is_valid():
            rating = form.cleaned_data["rating"]
            text = form.cleaned_data.get("text", "")

            if request.user.is_authenticated:
                # Upsert: update existing comment or create a new one
                comment, created = Comment.objects.get_or_create(
                    product=product, user=request.user, defaults={"rating": rating, "text": text}
                )
                if not created:
                    comment.rating = rating
                    comment.text = text
                    comment.save()
                messages.success(request, "Your rating was {}.".format("submitted" if created else "updated"))
            else:
                # Guest: create a new comment (no uniqueness constraint)
                comment = form.save(commit=False)
                comment.product = product
                comment.save()
                messages.success(request, "Thank you for your rating.")
            request.session["empty_form"] = True
            return redirect("product_detail", category_slug=category_slug, pk=product.pk)
    else:
        # Pre-fill form for authenticated user with existing comment (if any)
        initial = {}
        if request.user.is_authenticated and not request.session.pop("empty_form", False):
            existing = product.comments.filter(user=request.user).first()
            if existing:
                initial = {"rating": existing.rating, "text": existing.text}
        form = CommentForm(initial=initial)

    return render(
        request,
        "product.html",
        {"product": product, "comments": comments, "related_products": related_products, "form": form},
    )
