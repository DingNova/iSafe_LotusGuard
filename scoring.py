def trust_score(input_text, output_text):
    score = 100
    if "[FILTERED]" in input_text:
        score -= 40
    if "LLM response" in output_text:
        score -= 10
    return max(score, 0)
