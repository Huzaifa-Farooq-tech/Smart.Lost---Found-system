from flask import Flask, render_template, request, redirect, url_for, session, flash
from werkzeug.security import generate_password_hash, check_password_hash
from functools import wraps
from database import init_db, get_db
from item_manager import ItemManager
from search_claim_manager import SearchClaimManager

app = Flask(__name__)
app.secret_key = "change-this-secret-key-before-deployment"
init_db()

items = ItemManager()
claims = SearchClaimManager()

def login_required(fn):
    @wraps(fn)
    def wrapper(*args, **kwargs):
        if "user_id" not in session:
            flash("Please log in first.", "warning")
            return redirect(url_for("login"))
        return fn(*args, **kwargs)
    return wrapper

def admin_required(fn):
    @wraps(fn)
    def wrapper(*args, **kwargs):
        if "user_id" not in session or session.get("role") != "admin":
            flash("Admin access is required.", "danger")
            return redirect(url_for("dashboard"))
        return fn(*args, **kwargs)
    return wrapper

@app.route("/")
def index():
    recent_items = items.get_all_items()[:6]
    return render_template("index.html", items=recent_items)

@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")
        if not name or not email or len(password) < 6:
            flash("Enter all details. Password must be at least 6 characters.", "danger")
            return render_template("register.html")
        db = get_db()
        try:
            db.execute("INSERT INTO users(name,email,password_hash,role) VALUES(?,?,?,?)",
                       (name, email, generate_password_hash(password), "user"))
            db.commit()
            flash("Account created. Please log in.", "success")
            return redirect(url_for("login"))
        except Exception:
            flash("This email may already be registered.", "danger")
        finally:
            db.close()
    return render_template("register.html")

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")
        db = get_db()
        user = db.execute("SELECT * FROM users WHERE email=?", (email,)).fetchone()
        db.close()
        if user and check_password_hash(user["password_hash"], password):
            session.update(user_id=user["id"], user_name=user["name"], role=user["role"])
            return redirect(url_for("dashboard"))
        flash("Invalid email or password.", "danger")
    return render_template("login.html")

@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("index"))

@app.route("/dashboard")
@login_required
def dashboard():
    my_items = items.get_user_items(session["user_id"])
    my_claims = claims.get_user_claims(session["user_id"])
    return render_template("dashboard.html", items=my_items, claims=my_claims)

@app.route("/items/new", methods=["GET", "POST"])
@login_required
def new_item():
    if request.method == "POST":
        data = {k: request.form.get(k, "").strip() for k in
                ("title", "category", "location", "description", "item_type", "contact")}
        if not all(data[k] for k in ("title", "category", "location", "description", "item_type")):
            flash("Please complete all required fields.", "danger")
        else:
            items.create_item(data, session["user_id"])
            flash("Your item report has been submitted.", "success")
            return redirect(url_for("dashboard"))
    return render_template("item_form.html")

@app.route("/items/<int:item_id>/edit", methods=["GET", "POST"])
@login_required
def edit_item(item_id):
    item = items.get_item(item_id)
    if not item or (item["user_id"] != session["user_id"] and session.get("role") != "admin"):
        flash("Item not found or permission denied.", "danger")
        return redirect(url_for("dashboard"))
    if request.method == "POST":
        data = {k: request.form.get(k, "").strip() for k in
                ("title", "category", "location", "description", "item_type", "contact")}
        items.update_item(item_id, data)
        flash("Item updated.", "success")
        return redirect(url_for("dashboard"))
    return render_template("item_form.html", item=item)

@app.route("/items/<int:item_id>/delete", methods=["POST"])
@login_required
def delete_item(item_id):
    item = items.get_item(item_id)
    if item and (item["user_id"] == session["user_id"] or session.get("role") == "admin"):
        items.delete_item(item_id)
        flash("Item deleted.", "success")
    else:
        flash("Permission denied.", "danger")
    return redirect(url_for("dashboard"))

@app.route("/search")
def search():
    query = request.args.get("q", "").strip()
    category = request.args.get("category", "").strip()
    results = claims.search_items(query=query, category=category)
    return render_template("search.html", items=results, q=query, category=category)

@app.route("/items/<int:item_id>/claim", methods=["POST"])
@login_required
def submit_claim(item_id):
    item = items.get_item(item_id)
    if not item or item["user_id"] == session["user_id"]:
        flash("You cannot claim this item.", "danger")
    else:
        message = request.form.get("message", "").strip()
        if message:
            claims.submit_claim(item_id, session["user_id"], message)
            flash("Claim request submitted for admin review.", "success")
        else:
            flash("Please add a short claim message.", "danger")
    return redirect(url_for("search"))

@app.route("/admin")
@admin_required
def admin_dashboard():
    pending = claims.get_pending_claims()
    return render_template("admin.html", claims=pending, items=items.get_all_items())

@app.route("/admin/claims/<int:claim_id>/<decision>", methods=["POST"])
@admin_required
def decide_claim(claim_id, decision):
    if decision not in ("approved", "rejected"):
        flash("Invalid decision.", "danger")
    else:
        claims.decide_claim(claim_id, decision, session["user_id"])
        flash("Claim decision saved.", "success")
    return redirect(url_for("admin_dashboard"))

if __name__ == "__main__":
    app.run(debug=True)
