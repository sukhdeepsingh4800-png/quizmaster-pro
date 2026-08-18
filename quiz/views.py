import json

from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse

from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User

from django.db.models import Q

from .models import Category, Question, Result


# ============================================================
# HOME
# ============================================================

def home(request):
    return render(
        request,
        "quiz/home.html"
    )


# ============================================================
# REGISTER
# ============================================================

def register(request):

    if request.method == "POST":

        username = request.POST.get("username", "").strip()
        email = request.POST.get("email", "").strip()
        password = request.POST.get("password", "")
        confirm_password = request.POST.get("confirm_password", "")

        # Empty field validation
        if not username or not email or not password:

            messages.error(
                request,
                "Please fill in all required fields."
            )

            return redirect("register")

        # Password validation
        if password != confirm_password:

            messages.error(
                request,
                "Passwords do not match."
            )

            return redirect("register")

        # Username validation
        if User.objects.filter(
            username=username
        ).exists():

            messages.error(
                request,
                "Username already exists."
            )

            return redirect("register")

        # Create user
        User.objects.create_user(
            username=username,
            email=email,
            password=password
        )

        messages.success(
            request,
            "Registration Successful."
        )

        return redirect("login")

    return render(
        request,
        "quiz/register.html"
    )


# ============================================================
# LOGIN
# ============================================================

def user_login(request):

    if request.method == "POST":

        username = request.POST.get(
            "username",
            ""
        ).strip()

        password = request.POST.get(
            "password",
            ""
        )

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:

            login(
                request,
                user
            )

            return redirect("dashboard")

        messages.error(
            request,
            "Invalid Username or Password."
        )

    return render(
        request,
        "quiz/login.html"
    )


# ============================================================
# LOGOUT
# ============================================================

@login_required
def user_logout(request):

    logout(request)

    messages.success(
        request,
        "Logged out successfully."
    )

    return redirect("login")


# ============================================================
# DASHBOARD
# ============================================================

@login_required
def dashboard(request):

    # --------------------------------------------------------
    # Basic statistics
    # --------------------------------------------------------

    categories = Category.objects.all()

    total_categories = Category.objects.count()

    total_questions = Question.objects.count()

    # User's quiz results
    results = (
        Result.objects
        .filter(user=request.user)
        .select_related("category")
        .order_by("-created_at")
    )

    quizzes_attempted = results.count()

    # --------------------------------------------------------
    # Highest score
    # --------------------------------------------------------

    highest_score = max(
        [result.score for result in results],
        default=0
    )

    # --------------------------------------------------------
    # Average percentage
    # --------------------------------------------------------

    average_percentage = round(
        sum(
            result.percentage
            for result in results
        ) / quizzes_attempted,
        2
    ) if quizzes_attempted > 0 else 0

    # --------------------------------------------------------
    # Recent activity
    # --------------------------------------------------------

    recent_results = results[:5]

    # --------------------------------------------------------
    # USER LEVEL + BADGE
    # --------------------------------------------------------

    if average_percentage >= 90:

        level = "Quiz Master 👑"
        badge = "👑"

    elif average_percentage >= 75:

        level = "Gold 🥇"
        badge = "🥇"

    elif average_percentage >= 60:

        level = "Silver 🥈"
        badge = "🥈"

    elif average_percentage >= 40:

        level = "Bronze 🥉"
        badge = "🥉"

    else:

        level = "Beginner 🎯"
        badge = "🎯"

    # --------------------------------------------------------
    # PERFORMANCE CHART
    #
    # Chart uses chronological order:
    # Oldest quiz -> Newest quiz
    # --------------------------------------------------------

    chart_results = list(
        Result.objects
        .filter(user=request.user)
        .order_by("created_at")
    )

    # Keep the chart clean if user has many attempts.
    # Last 12 attempts will be displayed.
    if len(chart_results) > 12:
        chart_results = chart_results[-12:]

    chart_labels = []
    chart_scores = []

    for index, result in enumerate(
        chart_results,
        start=1
    ):

        # Example:
        # Quiz 1
        # 17 Aug
        label = (
            f"Quiz {index} - "
            f"{result.created_at.strftime('%d %b')}"
        )

        chart_labels.append(label)

        chart_scores.append(
            float(result.percentage)
        )

    # --------------------------------------------------------
    # Context
    # --------------------------------------------------------

    context = {

        "categories": categories,

        "total_categories": total_categories,

        "total_questions": total_questions,

        "quizzes_attempted": quizzes_attempted,

        "highest_score": highest_score,

        "average_percentage": average_percentage,

        "recent_results": recent_results,

        # Chart.js requires valid JSON
        "chart_labels": json.dumps(
            chart_labels
        ),

        "chart_scores": json.dumps(
            chart_scores
        ),

        "level": level,

        "badge": badge,
    }

    return render(
        request,
        "quiz/dashboard.html",
        context
    )


# ============================================================
# CATEGORY LIST
# ============================================================

@login_required
def category_list(request):

    query = request.GET.get(
        "q",
        ""
    ).strip()

    categories = Category.objects.all()

    if query:

        categories = categories.filter(
            Q(
                name__icontains=query
            )
        )

    return render(
        request,
        "quiz/category.html",
        {
            "categories": categories,
            "query": query,
        }
    )


# ============================================================
# START QUIZ
# ============================================================

@login_required
def start_quiz(request, category_id):

    category = get_object_or_404(
        Category,
        id=category_id
    )

    questions = Question.objects.filter(
        category=category
    )

    # --------------------------------------------------------
    # Submit quiz
    # --------------------------------------------------------

    if request.method == "POST":

        review = []

        score = 0

        total = questions.count()

        for question in questions:

            selected_answer = request.POST.get(
                f"question_{question.id}"
            )

            # Check answer safely
            is_correct = (

                selected_answer

                and

                selected_answer.strip().lower()

                ==

                question.answer.strip().lower()

            )

            if is_correct:

                score += 1

            review.append({

                "question": question.question,

                "selected": (
                    selected_answer
                    if selected_answer
                    else "Not Answered"
                ),

                "correct": question.answer,

                "is_correct": is_correct,

            })

        # ----------------------------------------------------
        # Result calculations
        # ----------------------------------------------------

        wrong = total - score

        percentage = round(

            (score / total) * 100,

            2

        ) if total > 0 else 0

        # ----------------------------------------------------
        # Save result
        # ----------------------------------------------------

        result = Result.objects.create(

            user=request.user,

            category=category,

            score=score,

            total=total,

            percentage=percentage

        )

        return render(

            request,

            "quiz/result.html",

            {

                "review": review,

                "result": result,

                "category": category,

                "score": score,

                "total": total,

                "wrong": wrong,

                "percentage": percentage,

            }

        )

    # --------------------------------------------------------
    # Display quiz
    # --------------------------------------------------------

    return render(

        request,

        "quiz/start_quiz.html",

        {

            "category": category,

            "questions": questions,

        }

    )


# ============================================================
# HISTORY
# ============================================================

@login_required
def history(request):

    query = request.GET.get(
        "q",
        ""
    ).strip()

    results = (
        Result.objects
        .filter(user=request.user)
        .select_related("category")
    )

    if query:

        results = results.filter(
            Q(
                category__name__icontains=query
            )
        )

    results = results.order_by(
        "-created_at"
    )

    return render(

        request,

        "quiz/history.html",

        {
            "results": results,
            "query": query,
        }

    )


# ============================================================
# LEADERBOARD
# ============================================================

@login_required
def leaderboard(request):

    query = request.GET.get(
        "q",
        ""
    ).strip()

    results = (
        Result.objects
        .select_related(
            "user",
            "category"
        )
    )

    if query:

        results = results.filter(

            Q(
                user__username__icontains=query
            )

            |

            Q(
                category__name__icontains=query
            )

        )

    results = results.order_by(

        "-percentage",

        "-score",

        "created_at"

    )[:10]

    return render(

        request,

        "quiz/leaderboard.html",

        {
            "results": results,
            "query": query,
        }

    )


# ============================================================
# PROFILE
# ============================================================

@login_required
def profile(request):

    results = (
        Result.objects
        .filter(user=request.user)
        .select_related("category")
        .order_by("-created_at")
    )

    total_quizzes = results.count()

    total_score = sum(
        result.score
        for result in results
    )

    total_questions = sum(
        result.total
        for result in results
    )

    average_score = round(

        (total_score / total_questions) * 100,

        2

    ) if total_questions > 0 else 0

    best_score = max(

        [
            result.score
            for result in results
        ],

        default=0

    )

    context = {

        "results": results,

        "total_quizzes": total_quizzes,

        "total_score": total_score,

        "average_score": average_score,

        "best_score": best_score,

    }

    return render(

        request,

        "quiz/profile.html",

        context

    )


# ============================================================
# DOWNLOAD CERTIFICATE
# ============================================================

@login_required
def download_certificate(
    request,
    result_id
):

    result = get_object_or_404(

        Result,

        id=result_id,

        user=request.user

    )

    response = HttpResponse(

        content_type="application/pdf"

    )

    response["Content-Disposition"] = (

        'attachment; '
        'filename="certificate.pdf"'

    )

    p = canvas.Canvas(
        response
    )

    # --------------------------------------------------------
    # Border
    # --------------------------------------------------------

    p.setStrokeColor(
        navy
    )

    p.setLineWidth(
        5
    )

    p.rect(
        30,
        30,
        550,
        780
    )

    # --------------------------------------------------------
    # Title
    # --------------------------------------------------------

    p.setFont(
        "Helvetica-Bold",
        30
    )

    p.drawCentredString(

        300,

        760,

        "CERTIFICATE"

    )

    p.setFont(
        "Helvetica",
        18
    )

    p.drawCentredString(

        300,

        725,

        "Certificate of Achievement"

    )

    # --------------------------------------------------------
    # Student name
    # --------------------------------------------------------

    p.setFont(
        "Helvetica",
        15
    )

    p.drawCentredString(

        300,

        660,

        "This Certificate is Presented To"

    )

    p.setFont(
        "Helvetica-Bold",
        24
    )

    p.drawCentredString(

        300,

        620,

        request.user.username

    )

    # --------------------------------------------------------
    # Quiz details
    # --------------------------------------------------------

    p.setFont(
        "Helvetica",
        14
    )

    p.drawString(

        80,

        560,

        f"Quiz Category : {result.category.name}"

    )

    p.drawString(

        80,

        530,

        f"Score : {result.score}/{result.total}"

    )

    p.drawString(

        80,

        500,

        f"Percentage : {result.percentage}%"

    )

    p.drawString(

        80,

        470,

        (
            "Date : "
            f"{result.created_at.strftime('%d-%m-%Y')}"
        )

    )

    # --------------------------------------------------------
    # Signature
    # --------------------------------------------------------

    p.line(

        380,

        180,

        520,

        180

    )

    p.drawString(

        420,

        160,

        "Instructor"

    )

    # --------------------------------------------------------
    # Save PDF
    # --------------------------------------------------------

    p.save()

    return response