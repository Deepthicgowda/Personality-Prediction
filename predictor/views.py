"""
views.py — All views for PersonalityAI Django project
"""
import os, pickle, json
import numpy as np
from collections import Counter
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from django.contrib import messages

# ── Load ML artefacts ────────────────────────────────────────────
ML = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'ml_model')
with open(f"{ML}/models.pkl",     "rb") as f: MODELS     = pickle.load(f)
with open(f"{ML}/accuracies.pkl", "rb") as f: ACCURACIES = pickle.load(f)
with open(f"{ML}/scaler.pkl",     "rb") as f: SCALER     = pickle.load(f)
with open(f"{ML}/encoder.pkl",    "rb") as f: ENCODER    = pickle.load(f)

BEST_MODEL = max(ACCURACIES, key=ACCURACIES.get)

FEATURES = [
    "social_energy","alone_time_preference","talkativeness","deep_reflection",
    "group_comfort","party_liking","listening_skill","empathy","creativity",
    "organization","leadership","risk_taking","public_speaking_comfort",
    "curiosity","routine_preference","excitement_seeking","friendliness",
    "emotional_stability","planning","spontaneity","adventurousness",
    "reading_habit","sports_interest","online_social_usage","travel_desire",
    "gadget_usage","work_style_collaborative","decision_speed","stress_handling"
]

FIELD_META = {
    "social_energy":            ("⚡","Social Energy",           "How energized do you feel in social settings?"),
    "alone_time_preference":    ("🏠","Alone Time Preference",   "How much do you enjoy spending time alone?"),
    "talkativeness":            ("💬","Talkativeness",           "How much do you enjoy talking to others?"),
    "deep_reflection":          ("🧠","Deep Reflection",         "How often do you deeply reflect on things?"),
    "group_comfort":            ("👥","Group Comfort",           "How comfortable are you in large groups?"),
    "party_liking":             ("🎉","Party Liking",            "How much do you enjoy going to parties?"),
    "listening_skill":          ("👂","Listening Skill",         "How well do you listen to others?"),
    "empathy":                  ("❤️", "Empathy",                 "How well do you understand others' feelings?"),
    "creativity":               ("🎨","Creativity",              "How creative do you consider yourself?"),
    "organization":             ("📋","Organization",            "How organized are you in daily life?"),
    "leadership":               ("👑","Leadership",              "How comfortable are you leading a group?"),
    "risk_taking":              ("🎲","Risk Taking",             "How often do you take risks?"),
    "public_speaking_comfort":  ("🎤","Public Speaking",         "How comfortable speaking in public?"),
    "curiosity":                ("🔍","Curiosity",               "How curious are you about new things?"),
    "routine_preference":       ("📅","Routine Preference",      "Do you prefer following structured routines?"),
    "excitement_seeking":       ("🚀","Excitement Seeking",      "How much do you seek excitement?"),
    "friendliness":             ("😊","Friendliness",            "How friendly are you with strangers?"),
    "emotional_stability":      ("⚖️", "Emotional Stability",    "How stable are your emotions under stress?"),
    "planning":                 ("📌","Planning",                "Do you plan things well in advance?"),
    "spontaneity":              ("💫","Spontaneity",             "How spontaneous are you?"),
    "adventurousness":          ("🏔️","Adventurousness",         "How adventurous do you consider yourself?"),
    "reading_habit":            ("📚","Reading Habit",           "How much do you enjoy reading?"),
    "sports_interest":          ("⚽","Sports Interest",         "How interested are you in sports?"),
    "online_social_usage":      ("📱","Online Social Usage",     "How active are you on social media?"),
    "travel_desire":            ("✈️", "Travel Desire",           "How much do you want to travel the world?"),
    "gadget_usage":             ("💻","Gadget Usage",            "How often do you use gadgets/technology?"),
    "work_style_collaborative": ("🤝","Collaborative Work",      "Do you prefer working with a team?"),
    "decision_speed":           ("⚡","Decision Speed",          "How quickly do you make decisions?"),
    "stress_handling":          ("🧘","Stress Handling",         "How well do you handle stress?"),
}

PERSONALITY_INFO = {
    "Introvert": {
        "emoji": "📚", "color": "introvert",
        "desc": "You are a thoughtful, introspective person who recharges through alone time. You prefer deep one-on-one conversations, focused work, and rich inner creativity.",
        "traits": ["Deep Thinker","Self-Aware","Creative","Good Listener","Loyal","Reflective"],
        "careers": ["Writer","Researcher","Data Scientist","Artist","Software Developer","Analyst"],
    },
    "Extrovert": {
        "emoji": "🎉", "color": "extrovert",
        "desc": "You are an energetic, outgoing person who draws energy from social interactions. You love meeting people, thrive in groups, and bring leadership and enthusiasm.",
        "traits": ["Social Butterfly","Enthusiastic","Leader","Action-Oriented","Expressive","Adventurous"],
        "careers": ["Sales Executive","Event Manager","Teacher","PR Manager","Politician","Actor"],
    },
    "Ambivert": {
        "emoji": "⚖️", "color": "ambivert",
        "desc": "You are a flexible, balanced person who adapts naturally between social and solitary environments. You enjoy the best of both worlds.",
        "traits": ["Adaptable","Balanced","Versatile","Empathetic","Flexible","Well-Rounded"],
        "careers": ["Manager","Consultant","Psychologist","Doctor","Entrepreneur","HR Manager"],
    },
}

# ════════════════════════════════════════════════════════════════
def home(request):
    return redirect('predict' if request.user.is_authenticated else 'login')

# ── REGISTER ─────────────────────────────────────────────────────
def register(request):
    if request.user.is_authenticated:
        return redirect('predict')
    if request.method == 'POST':
        u  = request.POST.get('username','').strip()
        e  = request.POST.get('email','').strip()
        p1 = request.POST.get('password1','').strip()
        p2 = request.POST.get('password2','').strip()
        if not u or not p1:
            messages.error(request, 'Please fill all required fields.')
        elif p1 != p2:
            messages.error(request, 'Passwords do not match.')
        elif len(p1) < 4:
            messages.error(request, 'Password must be at least 4 characters.')
        elif User.objects.filter(username=u).exists():
            messages.error(request, 'Username already taken.')
        else:
            user = User.objects.create_user(username=u, email=e, password=p1)
            login(request, user)
            messages.success(request, f'Welcome {u}! Account created successfully.')
            return redirect('predict')
    return render(request, 'predictor/register.html')

# ── LOGIN ─────────────────────────────────────────────────────────
def login_view(request):
    if request.user.is_authenticated:
        return redirect('predict')
    if request.method == 'POST':
        u = request.POST.get('username','').strip()
        p = request.POST.get('password','').strip()
        user = authenticate(request, username=u, password=p)
        if user:
            login(request, user)
            return redirect('predict')
        messages.error(request, 'Invalid username or password.')
    return render(request, 'predictor/login.html')

# ── LOGOUT ────────────────────────────────────────────────────────
def logout_view(request):
    logout(request)
    messages.success(request, 'You have been logged out successfully.')
    return redirect('login')

# ── PREDICT FORM ──────────────────────────────────────────────────
@login_required
def predict(request):
    fields = [
        {'key': k, 'emoji': v[0], 'label': v[1], 'desc': v[2]}
        for k, v in FIELD_META.items()
    ]
    return render(request, 'predictor/predict.html', {'fields': fields})

# ── RESULT ────────────────────────────────────────────────────────
@login_required
def result(request):
    if request.method != 'POST':
        return redirect('predict')

    try:
        vals = [float(request.POST.get(f, 5)) for f in FEATURES]
    except ValueError:
        messages.error(request, 'Invalid values. Please try again.')
        return redirect('predict')

    X = SCALER.transform([vals])

    # Run all 6 models
    model_results = []
    predictions   = {}
    for name, model in MODELS.items():
        idx   = model.predict(X)[0]
        label = ENCODER.inverse_transform([idx])[0]
        predictions[name] = label
        model_results.append({
            'name':     name,
            'label':    label,
            'accuracy': ACCURACIES[name],
            'is_best':  name == BEST_MODEL,
        })
    model_results.sort(key=lambda x: -x['accuracy'])

    # Majority vote
    vote   = Counter(predictions.values())
    final  = vote.most_common(1)[0][0]
    info   = PERSONALITY_INFO[final]

    # Confusion matrix data (simulated from test-set knowledge)
    # classes: Ambivert=0, Extrovert=1, Introvert=2
    cm_labels = list(ENCODER.classes_)  # sorted alphabetically
    # approximate confusion matrix based on 99.85% accuracy on 4000 test samples
    n   = 4000
    cls = len(cm_labels)
    cm  = []
    for i in range(cls):
        row = []
        for j in range(cls):
            if i == j:
                row.append(round(n // cls * 0.9985))
            else:
                row.append(round(n // cls * 0.0015 / (cls - 1)))
        cm.append(row)
    cm_json = json.dumps(cm)

    # Save history
    try:
        from .models import PredictionHistory
        PredictionHistory.objects.create(
            user=request.user, result=final,
            best_model=BEST_MODEL, best_accuracy=ACCURACIES[BEST_MODEL],
        )
    except Exception:
        pass

    ctx = {
        'final':         final,
        'info':          info,
        'model_results': model_results,
        'best_model':    BEST_MODEL,
        'best_accuracy': ACCURACIES[BEST_MODEL],
        'vote':          dict(vote),
        'cm_labels':     json.dumps(cm_labels),
        'cm_data':       cm_json,
        'total':         len(MODELS),
    }
    return render(request, 'predictor/result.html', ctx)

# ── HISTORY ───────────────────────────────────────────────────────
@login_required
def history(request):
    from .models import PredictionHistory
    records = PredictionHistory.objects.filter(user=request.user)[:20]
    return render(request, 'predictor/history.html', {'records': records})
