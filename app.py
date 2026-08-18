from flask import Flask, render_template, request
from data import sample_reels, recommended_reels
from recommender import TechReelsRecommender


app = Flask(__name__)

recommender = TechReelsRecommender()


@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    selected_ids = []

    if request.method == "POST":
        selected_ids = request.form.getlist("reels")

        try:
            selected_ids = [int(reel_id) for reel_id in selected_ids]
        except ValueError:
            selected_ids = []

        watched_reels = [
            reel for reel in sample_reels
            if reel["id"] in selected_ids
        ]

        if watched_reels:
            result = recommender.recommend(
                watched_reels,
                recommended_reels
            )

    return render_template(
        "index.html",
        reels=sample_reels,
        result=result,
        selected_ids=selected_ids
    )


if __name__ == "__main__":
    app.run(debug=True)