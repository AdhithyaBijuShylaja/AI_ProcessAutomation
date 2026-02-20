from openai import OpenAI

def get_genai_recommendations(candidates: list, api_key: str) -> list:
    """
    Uses GenAI to generate Power Automate–style automation blueprints
    for detected automation candidates.
    """

    client = OpenAI(api_key=api_key)
    recommendations = []

    with open("prompts/automation_advisor.txt", "r", encoding="utf-8") as f:
        system_prompt = f.read()

    for candidate in candidates:
        user_prompt = (
            f"Activity: {candidate['activity']}\n"
            f"Department: {candidate['department']}\n"
            f"Duration (minutes): {candidate['duration_minutes']}\n"
            f"Risk level: {candidate['risk_level']}"
        )

        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {
                    "role": "system",
                    "content": system_prompt,
                },
                {
                    "role": "user",
                    "content": user_prompt,
                },
            ],
            temperature=0.3,
        )

        recommendations.append({
            "case_id": candidate["case_id"],
            "activity": candidate["activity"],
            "power_automate_blueprint": response.choices[0].message.content
        })

    return recommendations
