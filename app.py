
from flask import Flask, render_template_string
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


HTML = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">

    <title>Random Fact Generator</title>

    <style>
        * {
            box-sizing: border-box;
        }

        body {
            font-family: Arial, sans-serif;
            background: #f0f4ff;
            display: flex;
            justify-content: center;
            align-items: center;
            min-height: 100vh;
            margin: 0;
            padding: 20px;
        }

        .container {
            background: white;
            width: 100%;
            max-width: 500px;
            padding: 40px;
            border-radius: 18px;
            text-align: center;
            box-shadow: 0 8px 30px rgba(0, 0, 0, 0.08);
        }

        .icon {
            font-size: 50px;
        }

        h1 {
            color: #253b80;
            margin-bottom: 10px;
        }

        .subtitle {
            color: #777;
            margin-bottom: 30px;
        }

        .fact {
            background: #f0f4ff;
            padding: 25px;
            border-radius: 12px;
            margin-bottom: 25px;
            min-height: 120px;
            display: flex;
            justify-content: center;
            align-items: center;
        }

        .fact p {
            font-size: 18px;
            line-height: 1.6;
            color: #333;
        }

        button {
            width: 100%;
            padding: 15px;
            background: #405de6;
            color: white;
            border: none;
            border-radius: 9px;
            font-size: 16px;
            cursor: pointer;
        }

        button:hover {
            background: #3047c7;
        }

        .counter {
            margin-top: 25px;
            color: #888;
            font-size: 13px;
        }
    </style>
</head>

<body>
    <div class="container">

        <div class="icon">💡</div>

        <h1>Random Fact Generator</h1>

        <p class="subtitle">
            Discover something interesting every time!
        </p>

        <div class="fact">
            <p>{{ fact }}</p>
        </div>

        <form method="POST">
            <button type="submit">
                Generate Another Fact ✨
            </button>
        </form>

        <div class="counter">
            Discover from {{ total_facts }} interesting facts.
        </div>

    </div>
</body>
</html>
"""


@app.route("/", methods=["GET", "POST"])
def home():
    fact = random.choice(facts)

    return render_template_string(
        HTML,
        fact=fact,
        total_facts=len(facts)
    )


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
