from flask import (
    Flask,
    render_template,
    request,
    redirect,
    url_for,
    session
)

app = Flask(__name__)

app.secret_key = "nexora-secret-key"


@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        event_name = request.form["event_name"]
        event_type = request.form["event_type"]

        participants = int(request.form["participants"])
        food_cost = float(request.form["food_cost"])
        hall_rent = float(request.form["hall_rent"])
        prize_money = float(request.form["prize_money"])
        decoration_cost = float(
            request.form["decoration_cost"]
        )
        budget = float(request.form["budget"])

        start_time = request.form["start_time"]

        dance = request.form.get("dance")
        music = request.form.get("music")
        quiz = request.form.get("quiz")
        games = request.form.get("games")

        volunteers = []

        volunteer_1_name = request.form.get(
            "volunteer_1_name"
        )
        volunteer_1_role = request.form.get(
            "volunteer_1_role"
        )

        volunteer_2_name = request.form.get(
            "volunteer_2_name"
        )
        volunteer_2_role = request.form.get(
            "volunteer_2_role"
        )

        volunteer_3_name = request.form.get(
            "volunteer_3_name"
        )
        volunteer_3_role = request.form.get(
            "volunteer_3_role"
        )

        if volunteer_1_name != "":
            volunteers.append({
                "name": volunteer_1_name,
                "role": volunteer_1_role,
                "shift": "09:00 - 11:00"
            })

        if volunteer_2_name != "":
            volunteers.append({
                "name": volunteer_2_name,
                "role": volunteer_2_role,
                "shift": "11:00 - 13:00"
            })

        if volunteer_3_name != "":
            volunteers.append({
                "name": volunteer_3_name,
                "role": volunteer_3_role,
                "shift": "13:00 - 15:00"
            })

        food_total = participants * food_cost

        total_cost = (
            food_total
            + hall_rent
            + prize_money
            + decoration_cost
        )

        balance = budget - total_cost

        energy_score = 40

        if dance == "yes":
            energy_score = energy_score + 20

        if music == "yes":
            energy_score = energy_score + 15

        if quiz == "yes":
            energy_score = energy_score + 15

        if games == "yes":
            energy_score = energy_score + 10

        if energy_score >= 75:
            vibe = "HIGH ENERGY"
            vibe_class = "good"
        else:
            vibe = "NEEDS MORE ENERGY"
            vibe_class = "warning"

        if balance >= 0:
            budget_status = "BUDGET SAFE"
            budget_class = "good"
        else:
            budget_status = "BUDGET WARNING"
            budget_class = "danger"

        suggestions = []

        if balance < 0:
            suggestions.append(
                "Reduce decoration cost or find a sponsor."
            )

        if energy_score < 75:
            suggestions.append(
                "Add a dance, quiz, or audience game."
            )

        if participants > 200:
            suggestions.append(
                "Add more volunteers for crowd management."
            )

        if len(volunteers) < 3:
            suggestions.append(
                "Add at least three volunteers for smooth execution."
            )

        if food_total > total_cost * 0.50:
            suggestions.append(
                "Food cost is high. Choose a simple menu."
            )

        if hall_rent > total_cost * 0.30:
            suggestions.append(
                "Use a college seminar hall to reduce rent."
            )

        if len(suggestions) == 0:
            suggestions.append(
                "Your event plan is balanced and ready."
            )

        if event_type == "Cultural Fest":
            recommended = (
                "Dance Battle, Singing, Fashion Walk, Open Mic"
            )

        else:
            if event_type == "Technical Fest":
                recommended = (
                    "Coding Contest, Quiz, Project Expo, Tech Talk"
                )

            else:
                if event_type == "Freshers Party":
                    recommended = (
                        "Fun Games, Dance Battle, Talent Show, DJ"
                    )

                else:
                    recommended = (
                        "Games, Music, Quiz, Open Mic"
                    )

        schedule = [
            {
                "time": start_time,
                "title": "Registration and Welcome",
                "description": "Welcome participants and provide event details."
            },
            {
                "time": "10:00",
                "title": "Main Event Session",
                "description": "Conduct the main event activity."
            },
            {
                "time": "12:00",
                "title": "Energy Break",
                "description": "Use dance, music, quiz, or audience games."
            },
            {
                "time": "13:00",
                "title": "Lunch and Networking",
                "description": "Allow participants to relax and connect."
            },
            {
                "time": "14:30",
                "title": "Interactive Activities",
                "description": "Conduct games, quiz, open mic, or expo."
            },
            {
                "time": "16:00",
                "title": "Finale and Awards",
                "description": "Announce winners and close the event."
            }
        ]

        safety_score = 2

        if dance == "yes":
            safety_score = safety_score + 1

        if participants <= 200:
            safety_score = safety_score + 1

        if safety_score >= 4:
            safety_status = "SAFETY READY"
            safety_class = "good"
        else:
            safety_status = "CHECK SAFETY"
            safety_class = "warning"

        if participants > 200:
            volunteer_status = "MORE VOLUNTEERS NEEDED"
            volunteer_class = "warning"
        else:
            volunteer_status = "TEAM SIZE OK"
            volunteer_class = "good"

        result = {
            "event_name": event_name,
            "event_type": event_type,
            "participants": participants,
            "food_total": food_total,
            "hall_rent": hall_rent,
            "prize_money": prize_money,
            "decoration_cost": decoration_cost,
            "total_cost": total_cost,
            "budget": budget,
            "balance": balance,
            "energy_score": energy_score,
            "vibe": vibe,
            "vibe_class": vibe_class,
            "budget_status": budget_status,
            "budget_class": budget_class,
            "recommended": recommended,
            "safety_score": safety_score,
            "safety_status": safety_status,
            "safety_class": safety_class,
            "volunteer_status": volunteer_status,
            "volunteer_class": volunteer_class,
            "start_time": start_time
        }

        session["result"] = result
        session["suggestions"] = suggestions
        session["volunteers"] = volunteers
        session["schedule"] = schedule

        return redirect(url_for("result_page"))

    return render_template("index.html")


@app.route("/result")
def result_page():
    result = session.get("result")
    suggestions = session.get("suggestions")
    volunteers = session.get("volunteers")
    schedule = session.get("schedule")

    if result is None:
        return redirect(url_for("home"))

    return render_template(
        "result.html",
        result=result,
        suggestions=suggestions,
        volunteers=volunteers,
        schedule=schedule
    )


if __name__ == "__main__":
    app.run(debug=True)