import random
from typing import List, Dict, Any
from suspects import generate_suspects, Suspect, LOCATIONS

random.seed(99)

# -----------------------------
# Crime types
# -----------------------------
CRIME_TYPES = [
    "Theft", "Vandalism", "Assault", "Burglary", "Fraud",
    "Arson", "Smuggling", "Pickpocket", "Cybercrime", "Robbery"
]

# Crime → preferred locations
CRIME_LOCATIONS = {
    "Theft": ["Market", "Downtown", "Mall", "Docks"],
    "Vandalism": ["Park", "Industrial", "Downtown", "Warehouse"],
    "Assault": ["Downtown", "Residential", "Park"],
    "Burglary": ["Residential", "Suburbs", "Downtown"],
    "Fraud": ["Downtown", "Market", "Mall"],
    "Arson": ["Industrial", "Warehouse", "Docks"],
    "Smuggling": ["Docks", "Industrial", "Train Station"],
    "Pickpocket": ["Market", "Train Station", "Downtown"],
    "Cybercrime": ["Downtown", "Residential"],
    "Robbery": ["Market", "Bank", "Downtown", "Docks"]
}

# Crime → time preference
CRIME_TIMES = {
    "Theft": ["day", "night"],
    "Vandalism": ["night"],
    "Assault": ["night", "evening"],
    "Burglary": ["night"],
    "Fraud": ["day"],
    "Arson": ["night"],
    "Smuggling": ["night"],
    "Pickpocket": ["day"],
    "Cybercrime": ["day", "night"],
    "Robbery": ["day", "night"]
}

# Vague clue types (behavioral/circumstantial)
CLUE_TYPES = [
    "Spotted near location",
    "Carrying unusual items",
    "Acted unusually",
    "Visited area unexpectedly",
    "Left area quickly",
    "Avoided usual route",
    "Was seen loitering",
]

# -----------------------------
# Crime Generation
# -----------------------------
def select_crime_type() -> str:
    return random.choice(CRIME_TYPES)

def select_suspect(suspects: List[Suspect]) -> Suspect:
    return random.choice(suspects)

def select_location(crime_type: str, suspect: Suspect) -> str:
    # Prefer locations suspect is seen in and crime-preferred locations
    candidate_locs = [loc for loc, _ in suspect.visible.seen_locations if loc in CRIME_LOCATIONS.get(crime_type, LOCATIONS)]
    if candidate_locs:
        return random.choice(candidate_locs)
    return random.choice(CRIME_LOCATIONS.get(crime_type, LOCATIONS))

def select_time(crime_type: str, suspect: Suspect) -> str:
    crime_times = CRIME_TIMES.get(crime_type, ["day", "night"])
    if suspect.hidden.time_preference in crime_times:
        return suspect.hidden.time_preference
    return random.choice(crime_times)

def generate_evidence(suspect: Suspect, location: str) -> Dict[str, Any]:
    """
    Generate vague behavioral clues:
    - Probabilistic hints, cannot directly identify criminal
    - Each clue assigns probabilities to all suspects
    """
    num_clues = random.randint(2, 4)
    evidence = []

    for _ in range(num_clues):
        clue = random.choice(CLUE_TYPES)

        # Base probability for all suspects
        suspect_prob = {s: 0.1 for s in range(10)}

        # Increase probability for the real criminal
        suspect_prob[suspect.suspect_id] += 0.3

        # Slightly increase 1-2 other random suspects
        others = random.sample([i for i in range(10) if i != suspect.suspect_id], k=2)
        for o in others:
            suspect_prob[o] += 0.1

        # Normalize probabilities so sum ~1
        total = sum(suspect_prob.values())
        suspect_prob = {k: v / total for k, v in suspect_prob.items()}

        evidence.append({
            "clue": clue,
            "location": location,
            "suspect_prob": suspect_prob
        })

    return {"clues": evidence}

def generate_crime(suspects: List[Suspect]) -> Dict[str, Any]:
    suspect = select_suspect(suspects)
    crime_type = select_crime_type()
    location = select_location(crime_type, suspect)
    time = select_time(crime_type, suspect)
    evidence = generate_evidence(suspect, location)

    return {
        "crime_type": crime_type,
        "suspect_id": suspect.suspect_id,
        "suspect_name": suspect.visible.name,
        "location": location,
        "time": time,
        "evidence": evidence
    }

# -----------------------------
# Demo
# -----------------------------
if __name__ == "__main__":
    suspects = generate_suspects()
    crime = generate_crime(suspects)

    print("=== CRIME GENERATED ===")
    print(f"Crime Type: {crime['crime_type']}")
    print(f"Suspect: [{crime['suspect_id']}] {crime['suspect_name']}")
    print(f"Location: {crime['location']}")
    print(f"Time: {crime['time']}")
    print("Evidence:")
    for e in crime["evidence"]["clues"]:
        print(f" - {e['clue']} at {e['location']}")
        probs = ", ".join([f"{k}:{v:.2f}" for k, v in e['suspect_prob'].items()])
        print(f"   Probabilities: {probs}")
