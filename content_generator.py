def generate_content(subject, topic, level):

    if level == "Beginner":
        return f"""
        📘 Introduction to {topic} in {subject}

        {topic} is a basic concept in {subject}.
        This section explains fundamentals with simple examples.
        """

    elif level == "Intermediate":
        return f"""
        📗 Intermediate Guide to {topic}

        This covers working principles, examples,
        and practical implementation of {topic}.
        """

    else:
        return f"""
        📕 Advanced Concepts of {topic}

        This includes theoretical depth,
        real-world applications, and problem-solving techniques.
        """