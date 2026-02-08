import random
from dataclasses import dataclass
from typing import List, Tuple

# -----------------------------
# Setup
# -----------------------------
random.seed(42)

NAMES = [
    "Alex Morgan", "Samir Khan", "Lena Fischer", "Diego Alvarez",
    "Maya Patel", "Jonas Weber", "Aisha Rahman", "Tom Bennett",
    "Nina Rossi", "Victor Chen", "Priya Desai", "Mateo García",
    "Wei Li", "Soo-jin Park", "Olivia Schmidt", "Ricardo Silva",
    "Chloe Dubois", "Kenji Sato", "Anika Kapoor", "Carlos Ruiz",
    "Yuki Tanaka", "Johan Lindström", "Leila Abbasi", "Miguel Torres",
    "Hana Kim"
]

LOCATIONS = [
    "Market", "Downtown", "Residential", "Docks", "Industrial",
    "Suburbs", "Mall", "Train Station", "Warehouse", "Park"
]

JOBS = [
    "Clerk", "Driver", "Security Guard", "Shop Owner", "Freelancer",
    "Chef", "Journalist", "Taxi Driver", "Teacher", "Construction Worker"
]

JOB_PROBS = {
    "Clerk": 0.15, "Driver": 0.10, "Security Guard": 0.10, "Shop Owner": 0.10,
    "Freelancer": 0.15, "Chef": 0.10, "Journalist": 0.10, "Taxi Driver": 0.05,
    "Teacher": 0.10, "Construction Worker": 0.05
}

# Job → likely seen locations
BASE_JOB_LOCATIONS = {
    "Clerk": {"Downtown": 0.5, "Market": 0.2, "Mall": 0.2, "Residential": 0.1},
    "Driver": {"Docks": 0.3, "Industrial": 0.4, "Train Station": 0.2, "Downtown": 0.1},
    "Security Guard": {"Industrial": 0.4, "Docks": 0.3, "Warehouse": 0.2, "Downtown": 0.1},
    "Shop Owner": {"Market": 0.5, "Mall": 0.3, "Downtown": 0.2},
    "Freelancer": {"Downtown": 0.3, "Park": 0.3, "Market": 0.2, "Residential": 0.2},
    "Chef": {"Downtown": 0.4, "Market": 0.2, "Mall": 0.3, "Residential": 0.1},
    "Journalist": {"Downtown": 0.4, "Market": 0.3, "Train Station": 0.2, "Park": 0.1},
    "Taxi Driver": {"Downtown": 0.3, "Docks": 0.2, "Residential": 0.3, "Train Station": 0.2},
    "Teacher": {"Residential": 0.5, "Downtown": 0.4, "Suburbs": 0.1},
    "Construction Worker": {"Industrial": 0.5, "Docks": 0.3, "Warehouse": 0.2}
}

# Job → time preference
BASE_JOB_TIME = {
    "Clerk": ["day"],
    "Driver": ["day", "night"],
    "Security Guard": ["night"],
    "Shop Owner": ["day"],
    "Freelancer": ["day", "night"],
    "Chef": ["day", "evening"],
    "Journalist": ["day", "night"],
    "Taxi Driver": ["day", "night"],
    "Teacher": ["day"],
    "Construction Worker": ["day"]
}

# Job → realistic home probabilities
HOME_PROBS_BY_JOB = {
    "Clerk": {"Residential": 0.7, "Downtown": 0.2, "Suburbs": 0.1},
    "Driver": {"Residential": 0.5, "Downtown": 0.3, "Suburbs": 0.2},
    "Security Guard": {"Residential": 0.5, "Industrial": 0.3, "Docks": 0.2},
    "Shop Owner": {"Market": 0.5, "Residential": 0.4, "Downtown": 0.1},
    "Freelancer": {"Residential": 0.6, "Downtown": 0.3, "Suburbs": 0.1},
    "Chef": {"Residential": 0.6, "Downtown": 0.3, "Suburbs": 0.1},
    "Journalist": {"Downtown": 0.5, "Residential": 0.3, "Suburbs": 0.2},
    "Taxi Driver": {"Residential": 0.6, "Downtown": 0.4},
    "Teacher": {"Residential": 0.7, "Suburbs": 0.3},
    "Construction Worker": {"Residential": 0.6, "Industrial": 0.3, "Suburbs": 0.1}
}

BASE_SKILL = {
    "Clerk": "medium", "Driver": "medium", "Security Guard": "low", "Shop Owner": "high",
    "Freelancer": "medium", "Chef": "medium", "Journalist": "medium", "Taxi Driver": "medium",
    "Teacher": "low", "Construction Worker": "medium"
}

BASE_RISK = {
    "Clerk": "low", "Driver": "medium", "Security Guard": "low", "Shop Owner": "medium",
    "Freelancer": "high", "Chef": "medium", "Journalist": "medium", "Taxi Driver": "high",
    "Teacher": "low", "Construction Worker": "medium"
}

SKILL_LEVELS = ["low", "medium", "high"]
RISK_LEVELS = ["low", "medium", "high"]

# -----------------------------
# Data Classes
# -----------------------------
@dataclass
class HiddenTraits:
    mobility: str
    time_preference: str
    skill: str
    risk_tolerance: str

@dataclass
class VisibleAttributes:
    name: str
    age: int
    job: str
    home_location: str
    seen_locations: List[Tuple[str, float]]  # [(location, probability)]

@dataclass
class Suspect:
    suspect_id: int
    visible: VisibleAttributes
    hidden: HiddenTraits

# -----------------------------
# Helper Functions
# -----------------------------
def sample_job() -> str:
    return random.choices(list(JOB_PROBS.keys()), weights=list(JOB_PROBS.values()), k=1)[0]

def sample_age(job: str) -> int:
    if job in ["Security Guard", "Shop Owner"]:
        return random.randint(30, 60)
    elif job in ["Teacher", "Taxi Driver", "Driver", "Construction Worker"]:
        return random.randint(25, 55)
    elif job in ["Chef", "Journalist", "Freelancer", "Clerk"]:
        return random.randint(22, 45)
    return random.randint(22, 55)

def mobility_from_age_job(age: int, job: str) -> str:
    if age < 30:
        base = "high"
    elif age < 45:
        base = "medium"
    else:
        base = "low"
    if job in ["Driver", "Taxi Driver"] and base == "low":
        base = "medium"
    if job == "Security Guard" and base == "high":
        base = "medium"
    return base

def skill_risk_from_job_age(job: str, age: int) -> Tuple[str, str]:
    base_skill = BASE_SKILL[job]
    base_risk = BASE_RISK[job]
    if age > 50:
        if base_skill == "medium": base_skill = "high"
        if base_risk == "medium": base_risk = "low"
    if age < 25:
        if base_skill == "medium": base_skill = "low"
        if base_risk == "medium": base_risk = "high"
    skill = random.choices(SKILL_LEVELS, weights=[0.1,0.8,0.1] if base_skill=="medium" else [0.2,0.3,0.5])[0]
    risk = random.choices(RISK_LEVELS, weights=[0.1,0.7,0.2] if base_risk=="medium" else [0.2,0.3,0.5])[0]
    return skill, risk

def generate_home(job: str) -> str:
    probs_dict = HOME_PROBS_BY_JOB[job]
    return random.choices(list(probs_dict.keys()), weights=list(probs_dict.values()), k=1)[0]

def generate_seen_locations(job: str, home: str) -> List[Tuple[str, float]]:
    base = BASE_JOB_LOCATIONS[job]
    noisy_probs = {loc: max(0, min(1, p + random.uniform(-0.1, 0.1))) for loc, p in base.items()}
    if home in noisy_probs:
        noisy_probs[home] += 0.05
    total = sum(noisy_probs.values())
    normalized = {loc: p/total for loc, p in noisy_probs.items()}
    top_locs = sorted(normalized.items(), key=lambda x: x[1], reverse=True)[:3]
    total_top = sum(p for loc, p in top_locs)
    return [(loc, p/total_top) for loc, p in top_locs]

# -----------------------------
# Generators
# -----------------------------
def generate_visible(name: str, job: str) -> VisibleAttributes:
    age = sample_age(job)
    home = generate_home(job)
    seen_locations = generate_seen_locations(job, home)
    return VisibleAttributes(name=name, age=age, job=job, home_location=home, seen_locations=seen_locations)

def generate_hidden(job: str, age: int) -> HiddenTraits:
    mobility = mobility_from_age_job(age, job)
    time_preference = random.choice(BASE_JOB_TIME[job])
    skill, risk = skill_risk_from_job_age(job, age)
    return HiddenTraits(mobility=mobility, time_preference=time_preference, skill=skill, risk_tolerance=risk)

def generate_suspects(n: int = 10) -> List[Suspect]:
    random.shuffle(NAMES)
    suspects = []
    for i in range(n):
        name = NAMES[i]
        job = sample_job()
        visible = generate_visible(name, job)
        hidden = generate_hidden(job, visible.age)
        suspects.append(Suspect(suspect_id=i, visible=visible, hidden=hidden))
    return suspects

# -----------------------------
# Demo
# -----------------------------
if __name__ == "__main__":
    suspects = generate_suspects()
    print("=== DETECTIVE VIEW (VISIBLE) ===")
    for s in suspects:
        v = s.visible
        locs = ", ".join([f"{loc}({prob:.2f})" for loc, prob in v.seen_locations])
        print(f"[{s.suspect_id}] {v.name}, Age {v.age}, Job: {v.job}, Home: {v.home_location}, Seen: {locs}")

    print("\n=== HIDDEN TRAITS (ENGINE ONLY) ===")
    for s in suspects:
        h = s.hidden
        print(f"[{s.suspect_id}] Mobility: {h.mobility}, Time: {h.time_preference}, Skill: {h.skill}, Risk: {h.risk_tolerance}")
