from pydantic import BaseModel, Field
from typing import List, Dict, Optional

# --- Self-Discovery & Cognitive Models ---
class CognitiveAssessmentInput(BaseModel):
    logic_score: int = Field(..., ge=0, le=100)
    creativity_score: int = Field(..., ge=0, le=100)
    emotional_intelligence_score: int = Field(..., ge=0, le=100)
    problem_solving_score: int = Field(..., ge=0, le=100)

class PersonalityTraitInput(BaseModel):
    openness: int = Field(..., ge=0, le=100)
    conscientiousness: int = Field(..., ge=0, le=100)
    extraversion: int = Field(..., ge=0, le=100)
    agreeableness: int = Field(..., ge=0, le=100)
    neuroticism: int = Field(..., ge=0, le=100)

class CognitiveProfile(BaseModel):
    cognitive_scores: CognitiveAssessmentInput
    personality_traits: PersonalityTraitInput
    dominant_hemisphere: str # "Left", "Right", "Balanced"

# --- Bias Filter Models ---
class EvolutionExpectation(BaseModel):
    source: str # e.g., "Parental", "Societal", "Peer"
    expectation_type: str # e.g., "High Income", "Stability", "Status"
    intensity: int = Field(..., ge=0, le=10)

class BiasFilterInput(BaseModel):
    raw_profile: CognitiveProfile
    external_expectations: List[EvolutionExpectation]

class BiasAnalysisResult(BaseModel):
    authentic_profile: CognitiveProfile
    bias_impact_score: float # 0.0 to 1.0 (Higher means more influenced)
    filtered_traits: List[str] # Traits that were determined to be "driven by bias"

# --- Career Alignment Models ---
class CareerRecommendation(BaseModel):
    title: str
    match_percentage: float
    description: str
    required_skills: List[str]
    salary_range: str
    rationale: str # Why this matches the AUTHENTIC profile

class CareerRecommendationRequest(BaseModel):
    authentic_profile: CognitiveProfile

class CareerListResponse(BaseModel):
    recommendations: List[CareerRecommendation]

# --- Portfolio & Insights ---
class PortfolioRequest(BaseModel):
    user_name: str
    career_path: str
    top_skills: List[str]

class PortfolioResponse(BaseModel):
    portfolio_url: str # Simulation URL
    template_type: str
    
class InsightsRequest(BaseModel):
    user_id: str

class InsightsResponse(BaseModel):
    growth_chart_data: Dict[str, List[int]]
    summary: str

# --- Emotion Mode ---
class MoodInput(BaseModel):
    text_input: Optional[str] = None
    selected_emotion: Optional[str] = None # e.g., "Happy", "Anxious", "Focus"

class MoodAnalysisResult(BaseModel):
    detected_mood: str
    suggested_theme: Dict[str, str] # e.g., {"primary": "#color", "bg": "#color", "accent": "#color"}

# --- Cognitive Map ---
class CognitiveNode(BaseModel):
    id: str
    label: str
    value: float
    group: str # e.g., "Trait", "Skill"
    color: str

class CognitiveEdge(BaseModel):
    source: str
    target: str
    weight: float

class CognitiveMapData(BaseModel):
    nodes: List[CognitiveNode]
    edges: List[CognitiveEdge]

# --- Insights/History ---
class HistoryEntry(BaseModel):
    date: str
    type: str # "Assessment", "CareerCheck"
    summary: str

class InsightsHistory(BaseModel):
    entries: List[HistoryEntry]

