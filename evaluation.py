def evaluate_answers(answers):

    score = 0

    for answer in answers:
        if len(answer.strip()) > 20:
            score += 1

    percentage = (score / len(answers)) * 100

    return score, percentage