def detect_automation_candidates(traces: dict,
                                 min_duration_minutes: int = 15) -> list:
    """
    Identify automation candidates based on rule-based criteria.
    """
    candidates = []

    for case_id, events in traces.items():
        for event in events:
            if (
                event["event_type"] in ["manual", "approval"]
                and event["risk_level"] != "high"
                and event["duration_minutes"] >= min_duration_minutes
            ):
                candidates.append({
                    "case_id": case_id,
                    "activity": event["activity"],
                    "actor": event["actor"],
                    "department": event["department"],
                    "duration_minutes": event["duration_minutes"],
                    "risk_level": event["risk_level"]
                })

    return candidates
