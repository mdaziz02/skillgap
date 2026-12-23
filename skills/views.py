from django.shortcuts import render

def home(request):
    return render(request, 'home.html')

def check_skills(request):
    role_skills = {
        "Python Developer": ["Python", "Django", "SQL", "HTML", "CSS"],
        "Web Developer": ["HTML", "CSS", "JavaScript", "Python", "Django"],
        "Data Analyst": ["Python", "SQL"],
    }

    learning_links = {
        "Python": "https://www.w3schools.com/python/",
        "Django": "https://docs.djangoproject.com/en/stable/intro/tutorial01/",
        "SQL": "https://www.w3schools.com/sql/",
        "HTML": "https://www.w3schools.com/html/",
        "CSS": "https://www.w3schools.com/css/",
        "JavaScript": "https://www.w3schools.com/js/",
    }

    result = None
    if request.method == "POST":
        role = request.POST.get("role")
        user_skills = request.POST.getlist("skills")
        required = role_skills.get(role, [])
        missing = [
            {"name": skill, "link": learning_links.get(skill, "#")}
            for skill in required
            if skill not in user_skills
        ]
        matched = len(required) - len(missing)
        score = int((matched / len(required)) * 100) if required else 0

        result = {
            "role": role,
            "missing": missing,
            "score": score,
        }

    return render(request, 'check.html', {"result": result})