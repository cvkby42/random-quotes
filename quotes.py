import random

QUOTES = [
    "Keep pushing forward!",
    "Success comes to those who hustle.",
    "Never stop learning.",
    "Small steps every day.",
    "Focus, commit, deliver.",
    "Discipline beats motivation.",
    "Done is better than perfect.",
    "Dream big. Start small.",
    "Trust the process.",
    "Be your own rival."
]

def get_random_quote():
    return random.choice(QUOTES)

if __name__ == "__main__":
    print(get_random_quote())
