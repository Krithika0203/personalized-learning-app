def generate_quiz(topic, level):

    if level == "Beginner":
        return [
            f"What is {topic}?",
            f"Why is {topic} important?"
        ]

    elif level == "Intermediate":
        return [
            f"Explain how {topic} works.",
            f"Give a real-world example of {topic}."
        ]

    else:
        return [
            f"Discuss advanced applications of {topic}.",
            f"Compare {topic} with related concepts."
        ]