import random

moods = ["energetic", "lazy", "happy", "sad"]
recipes = {
    "energetic": ["Energy Smoothie: Blend bananas, spinach, and yogurt.", "Quick Stir-Fry: Veggies and tofu in a pan."],
    "lazy": ["Microwave Mug Cake: Mix flour, sugar, egg.", "Cheese Toast: Bread with cheese, toasted."],
    "happy": ["Fruit Salad: Chop fruits and mix.", "Ice Cream Sundae: Scoop and top with nuts."],
    "sad": ["Comfort Soup: Boil veggies in broth.", "Chocolate Bar: Unwrap and eat."]
}

def generate_haiku(recipe):
    lines = ["Delight in this treat,", recipe, "Mood lifted, complete."]
    return "\n".join(lines)

mood = input("Enter your mood (energetic, lazy, happy, sad): ").lower()
if mood in moods:
    suggestion = random.choice(recipes[mood])
    print(generate_haiku(suggestion))
else:
    print("Unknown mood. Try again!")
