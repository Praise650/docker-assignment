from flask import Flask, render_template, request
import random

app = Flask(__name__)

facts = [
    "Octopuses have three hearts.",
    "Honey can remain edible for thousands of years.",
    "A day on Venus is longer than its year.",
    "Bananas are berries, but strawberries are not.",
    "Sharks existed before trees.",
    "The Eiffel Tower can grow taller during hot weather.",
    "A group of flamingos is called a flamboyance.",
    "Dolphins have unique whistles that identify them.",
    "Wombats produce cube-shaped poop.",
    "The human heart beats around 100,000 times daily.",
    "Butterflies taste using their feet.",
    "An ostrich's eye is bigger than its brain.",
    "There are more possible chess games than atoms in the observable universe.",
    "The shortest war in recorded history lasted less than an hour.",
    "A snail can sleep for several years under certain conditions.",
    "Cows have best friends and can become stressed when separated.",
    "The Moon is slowly moving away from Earth.",
    "A cloud can weigh over a million pounds.",
    "Koalas have fingerprints similar to human fingerprints.",
    "The inventor of the Pringles can was buried in one.",
    "Some turtles can breathe through their rear ends.",
    "A blue whale's heart can weigh as much as a small car.",
    "There are more trees on Earth than stars in the Milky Way.",
    "An adult human has 206 bones.",
    "The fingerprints of a koala are difficult to distinguish from human ones.",
    "A bolt of lightning is hotter than the surface of the Sun.",
    "Sea otters hold hands while sleeping to avoid drifting apart.",
    "The dot over a lowercase i or j is called a tittle.",
    "The world's largest desert is Antarctica.",
    "A rainbow is actually a full circle, although we usually see only an arc."
]


@app.route("/", methods=["GET", "POST"])
def home():

    if request.method == "POST":
        print("Generate Another Fact button clicked!")

    fact = random.choice(facts)

    return render_template(
        "index.html",
        fact=fact,
        total_facts=len(facts)
    )


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
