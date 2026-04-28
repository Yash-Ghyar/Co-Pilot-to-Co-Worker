import random

def generate_confidence(task):
    task = task.lower()

    if any(word in task for word in ["loan", "finance", "credit"]):
        return round(random.uniform(70, 90), 2)

    elif any(word in task for word in ["fraud", "risk", "suspicious"]):
        return round(random.uniform(60, 85), 2)

    elif any(word in task for word in ["system", "logs", "server", "performance"]):
        return round(random.uniform(75, 95), 2)

    elif any(word in task for word in ["email", "spam", "message"]):
        return round(random.uniform(65, 85), 2)

    elif any(word in task for word in ["priority", "urgent", "task"]):
        return round(random.uniform(65, 88), 2)

    else:
        return round(random.uniform(60, 80), 2)


def generate_explanation(task, decision):
    task = task.lower()

    if any(word in task for word in ["loan", "finance", "credit"]):
        return f"The system evaluated financial risk factors and returned '{decision}' due to moderate confidence in approval criteria."

    elif any(word in task for word in ["fraud", "risk", "suspicious"]):
        return f"The system detected unusual or risky patterns and marked the task as '{decision}' to prevent potential threats."

    elif any(word in task for word in ["system", "logs", "server", "performance"]):
        return f"The system analyzed operational metrics and concluded '{decision}' based on stable system performance."

    elif any(word in task for word in ["email", "spam", "message"]):
        return f"The system analyzed communication patterns and suggested '{decision}' due to uncertain classification."

    elif any(word in task for word in ["priority", "urgent", "task"]):
        return f"The system evaluated urgency and importance, resulting in '{decision}' with moderate confidence."

    else:
        return f"The system could not clearly classify the task and returned '{decision}' to ensure safe human intervention."