def ai_decision(task):
    task = task.lower()

    if any(word in task for word in ["loan", "finance", "credit"]):
        return "Task Needs Review"

    elif any(word in task for word in ["fraud", "risk", "suspicious"]):
        return "Task Rejected"

    elif any(word in task for word in ["system", "logs", "performance", "server"]):
        return "Task Approved"

    elif any(word in task for word in ["email", "spam", "message"]):
        return "Task Needs Review"

    elif any(word in task for word in ["priority", "urgent", "task"]):
        return "Task Needs Review"

    else:
        return "Task Needs Review"