from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

BRANCHES = [
    {"name": "مصر الجديدة", "address": " مصر الجديدة، القاهرة",},
    {"name": "الشيراتون", "address": "شيراتون  القاهرة"},
]

COURSES = [
    {"icon":"🤖","title":"الذكاء الاصطناعي و تعلّم الآلة","slug":"ai"},
    {"icon":"📱","title":"تطوير تطبيقات الموبايل","slug":"mobile"},
    {"icon":"🕹️","title":"تطوير الألعاب","slug":"games"},
    {"icon":"🌐","title":"تطوير الويب","slug":"web"},
    {"icon":"🐍","title":"Python و علوم البيانات","slug":"python"},
    {"icon":"🎮","title":"Minecraft Education","slug":"minecraft"},
    {"icon":"🧩","title":"برمجة ثلاثية الأبعاد (AR/VR)","slug":"3d"},
    {"icon":"🎨","title":"واجهة المستخدم UI/UX","slug":"uiux"},
]

STATS = {"graduates": 0, "training_hours": 0, "happy_parents": 0, "rating": 4.9}

@app.context_processor
def inject_globals():
    return dict(branches=BRANCHES, courses=COURSES, stats=STATS)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/pricing")
def pricing():
    return render_template("pricing.html")

@app.route("/projects")
def projects():
    return render_template("projects.html")

@app.route("/faq")
def faq():
    return render_template("faq.html")

@app.route("/contact", methods=["GET","POST"])
def contact():
    if request.method == "POST":
        data = {k: request.form.get(k) for k in ["name","email","phone","message"]}
        return jsonify({"ok": True, "msg": "تم استلام رسالتك. سنتواصل معك قريبًا.", "data": data})
    return render_template("contact.html")

@app.route("/about")
def about():
    return render_template("about.html")

if __name__ == "__main__":
    app.run(debug=True)
