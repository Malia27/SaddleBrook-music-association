from decimal import Decimal
from flask import Flask, flash, redirect, render_template, request, url_for
from models import FundingInquiry, db

app = Flask(__name__)
app.secret_key = "replace-with-a-secure-random-string"
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///site.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db.init_app(app)


@app.route("/")
def home():
    return render_template("base.html")


@app.route("/mission")
def mission():
    return render_template("mission.html")


@app.route("/events")
def events():
    return render_template("events.html")


@app.route("/send_inquiry", methods=["GET", "POST"])
def send_inquiry():
    if request.method == "POST":
        inquiry = FundingInquiry(
            contact_name=(request.form.get("contact_name") or "").strip(),
            email=(request.form.get("email") or "").strip(),
            phone=(request.form.get("phone") or "").strip(),
            event_title=(request.form.get("event_title") or "").strip(),
            description=(request.form.get("description") or "").strip(),
            estimated_cost=Decimal(request.form.get("estimated_cost") or "0.00"),
        )

        db.session.add(inquiry)
        db.session.commit()

        flash(
            "Inquiry submitted successfully! The team will review your inquiry and contact you soon.",
            "success",
        )
        return redirect(url_for("send_inquiry"))

    return render_template("send_inquiry.html")

@app.route("/gallery")
def gallery():
    return render_template("gallery.html")


if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=True)