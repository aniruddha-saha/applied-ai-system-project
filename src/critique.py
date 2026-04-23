def system_critique(confidence, bias_message):
    messages = []

    # Low confidence warning
    if confidence < 0.7:
        messages.append(
            "Low confidence: recommendations may not match user preferences well."
        )

    # Bias awareness
    if "bias" in bias_message.lower():
        messages.append(
            "System detected genre bias and attempted to diversify results."
        )

    # If everything looks good
    if not messages:
        return "System is confident in these recommendations."

    return " ".join(messages)