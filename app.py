from flask import Flask, render_template, request, redirect, url_for, flash

app = Flask(__name__)
app.secret_key = "rjcourier_secret"

# In-memory database (replace with real DB later)
bookings = []
tracking_data = {}

# Home Page
@app.route("/")
def home():
    return render_template("index.html")

# About Page
@app.route("/about")
def about():
    return render_template("about.html")

# Contact Page
@app.route("/contact")
def contact():
    return render_template("contact.html")

# Booking Page
@app.route("/booking", methods=["GET", "POST"])
def booking():
    if request.method == "POST":
        name = request.form["name"]
        address = request.form["address"]
        destination = request.form["destination"]
        tracking_id = str(len(bookings) + 1)

        booking = {
            "id": tracking_id,
            "name": name,
            "address": address,
            "destination": destination,
            "status": "Booked"
        }
        bookings.append(booking)
        tracking_data[tracking_id] = booking
        flash(f"Booking successful! Your Tracking ID is {tracking_id}", "success")
        return redirect(url_for("success", tracking_id=tracking_id))

    return render_template("booking.html")

# Success Page
@app.route("/success/<tracking_id>")
def success(tracking_id):
    return render_template("success.html", tracking_id=tracking_id)

# Tracking Page
@app.route("/track", methods=["GET", "POST"])
def track():
    if request.method == "POST":
        tracking_id = request.form["tracking_id"]
        booking = tracking_data.get(tracking_id)
        if booking:
            return render_template("track.html", booking=booking)
        else:
            flash("Tracking ID not found!", "danger")
            return redirect(url_for("track"))
    return render_template("track.html")

# Payment Page
@app.route("/payment", methods=["GET", "POST"])
def payment():
    if request.method == "POST":
        amount = request.form["amount"]
        flash(f"Payment of ₹{amount} successful!", "success")
        return redirect(url_for("home"))
    return render_template("payment.html")

# Admin Page
@app.route("/admin")
def admin():
    return render_template("admin.html", bookings=bookings)

# Edit Booking (Admin)
@app.route("/edit/<tracking_id>", methods=["GET", "POST"])
def edit(tracking_id):
    booking = tracking_data.get(tracking_id)
    if not booking:
        flash("Booking not found!", "danger")
        return redirect(url_for("admin"))

    if request.method == "POST":
        booking["status"] = request.form["status"]
        flash("Booking updated successfully!", "success")
        return redirect(url_for("admin"))

    return render_template("edit.html", booking=booking)


if __name__ == "__main__":
    app.run(debug=True)
