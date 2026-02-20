import os
from dotenv import load_dotenv

from log_analyzer import load_event_log, build_process_traces
from candidate_detector import detect_automation_candidates
from genai_recommender import get_genai_recommendations


def main():
    # Load environment variables
    load_dotenv()
    openai_api_key = os.getenv("OPENAI_API_KEY")

    if not openai_api_key:
        raise ValueError("OPENAI_API_KEY not found. Please set it in the .env file.")

    # Step 1: Load workflow event logs
    df = load_event_log("data/service_request_logs.csv")

    # Step 2: Build process traces (case-wise workflows)
    traces = build_process_traces(df)

    # Step 3: Detect automation candidates
    candidates = detect_automation_candidates(traces)

    print("\n=== Automation Candidates ===\n")
    for c in candidates:
        print(c)

    # Step 4: GenAI-based automation recommendations
    recommendations = get_genai_recommendations(
        candidates=candidates,
        api_key=openai_api_key
    )

    print("\n=== GenAI Automation Recommendations ===\n")
    for r in recommendations:
        print(f"Case ID: {r['case_id']}")
        print(f"Activity: {r['activity']}")
        print(r["power_automate_blueprint"])
        print("-" * 60)


if __name__ == "__main__":
    main()
