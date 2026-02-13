from .schemas import (
    CognitiveAssessmentInput, PersonalityTraitInput, CognitiveProfile,
    BiasFilterInput, BiasAnalysisResult, CareerRecommendation, CareerListResponse,
    PortfolioResponse, MoodInput, MoodAnalysisResult, CognitiveMapData, CognitiveNode, CognitiveEdge,
    InsightsHistory, HistoryEntry
)
import random

def calculate_cognitive_profile(
    cognitive_scores: CognitiveAssessmentInput, 
    personality_traits: PersonalityTraitInput
) -> CognitiveProfile:
    """
    Logic to determine dominant hemisphere and aggregate profile.
    (Mock Implementation)
    """
    # Simple mock logic: if logic > creativity -> Left, else Right
    if cognitive_scores.logic_score > cognitive_scores.creativity_score:
        hemisphere = "Left"
    elif cognitive_scores.creativity_score > cognitive_scores.logic_score:
        hemisphere = "Right"
    else:
        hemisphere = "Balanced"
        
    return CognitiveProfile(
        cognitive_scores=cognitive_scores,
        personality_traits=personality_traits,
        dominant_hemisphere=hemisphere
    )

def analyze_bias(input_data: BiasFilterInput) -> BiasAnalysisResult:
    """
    Mock AI model to filter out biases.
    Reduces scores in areas heavily influenced by external expectations.
    """
    # Deep copy to avoid mutating original request if used elsewhere
    authentic_scores = input_data.raw_profile.cognitive_scores.copy()
    authentic_traits = input_data.raw_profile.personality_traits.copy()
    
    impact_score = 0.0
    filtered_traits = []
    
    # Mock Logic: If "High Income" expectation exists, reduce "Logic" score if it's artificially high
    # This simulates finding the "True" self beneath pressure.
    for exp in input_data.external_expectations:
        impact_score += exp.intensity * 0.1
        if exp.expectation_type == "High Income":
             # Fake adjustment: Maybe user isn't actually that logical, just forced to be.
             authentic_scores.logic_score = max(0, authentic_scores.logic_score - (exp.intensity * 2))
             filtered_traits.append("Artificially Inflated Logic")
        
        if exp.expectation_type == "Stability":
            # Maybe user is actually more open/risk-taking than they act
            authentic_traits.openness = min(100, authentic_traits.openness + (exp.intensity * 2))
            filtered_traits.append("Suppressed Openness")

    return BiasAnalysisResult(
        authentic_profile=CognitiveProfile(
            cognitive_scores=authentic_scores,
            personality_traits=authentic_traits,
            dominant_hemisphere=input_data.raw_profile.dominant_hemisphere # Simplify: keep same for now
        ),
        bias_impact_score=min(1.0, impact_score),
        filtered_traits=filtered_traits
    )

def recommend_careers_logic(profile: CognitiveProfile) -> CareerListResponse:
    """
    Mock ML model to recommend careers based on Authentic Profile.
    """
    recommendations = []
    
    # Rule-based mock recommendations
    if profile.dominant_hemisphere == "Right" or profile.personality_traits.openness > 70:
        recommendations.append(CareerRecommendation(
            title="UX/UI Designer",
            match_percentage=0.95,
            description="Design intuitive and beautiful user interfaces.",
            required_skills=["Creativity", "Empathy", "Visual Design"],
            salary_range="$70k - $120k",
            rationale="High Creativity and Openness scores match this role."
        ))
        recommendations.append(CareerRecommendation(
            title="Creative Director",
            match_percentage=0.88,
            description="Lead creative teams and shape brand identities.",
            required_skills=["Leadership", "Vision", "Design"],
            salary_range="$90k - $150k",
            rationale="Strong visionary traits detected."
        ))
        
    if profile.cognitive_scores.logic_score > 70 or profile.dominant_hemisphere == "Left":
         recommendations.append(CareerRecommendation(
            title="Data Scientist",
            match_percentage=0.92,
            description="Analyze complex data to drive business decisions.",
            required_skills=["Python", "Statistics", "Machine Learning"],
            salary_range="$100k - $160k",
            rationale="High Logic and Problem Solving scores."
        ))
         recommendations.append(CareerRecommendation(
            title="Backend Engineer",
            match_percentage=0.85,
            description="Build robust server-side applications.",
            required_skills=["System Design", "Algorithms", "Database Management"],
            salary_range="$90k - $150k",
            rationale="Strong structural thinking capabilities."
        ))
         
    # Fallback
    if not recommendations:
         recommendations.append(CareerRecommendation(
            title="Product Manager",
            match_percentage=0.80,
            description="Bridge the gap between business, tech, and design.",
            required_skills=["Communication", "Strategy", "Prioritization"],
            salary_range="$110k - $170k",
            rationale="Balanced profile suitable for cross-functional roles."
        ))

    return CareerListResponse(recommendations=recommendations)

def generate_mock_portfolio(user_name: str, career_path: str) -> PortfolioResponse:
    return PortfolioResponse(
        portfolio_url=f"https://neurapath.app/p/{user_name.lower().replace(' ', '-')}",
        template_type="Modern Minimalist" if "Designer" in career_path else "Tech Doc"
    )

def analyze_mood_logic(input_data: MoodInput) -> MoodAnalysisResult:
    """
    Mock sentiment analysis to detect mood and suggest UI theme.
    """
    mood = "Neutral"
    if input_data.selected_emotion:
        mood = input_data.selected_emotion
    elif input_data.text_input:
        text = input_data.text_input.lower()
        if any(w in text for w in ["sad", "anxious", "stress", "worry"]):
            mood = "Calm" # Suggest calming theme
        elif any(w in text for w in ["happy", "excited", "great", "good"]):
            mood = "Energetic"
        elif any(w in text for w in ["focus", "work", "study", "code"]):
            mood = "Focus"
            
    # Theme mapping
    themes = {
        "Neutral": {"primary": "#3B82F6", "bg": "#FFFFFF", "accent": "#60A5FA"}, # Blue
        "Calm": {"primary": "#10B981", "bg": "#F0FDF4", "accent": "#34D399"},   # Green/Teal
        "Energetic": {"primary": "#F59E0B", "bg": "#FFFBEB", "accent": "#FBBF24"}, # Amber/Orange
        "Focus": {"primary": "#6366F1", "bg": "#EEF2FF", "accent": "#818CF8"},   # Indigo
        "Anxious": {"primary": "#8B5CF6", "bg": "#F3E8FF", "accent": "#A78BFA"},  # Purple (Soothing)
    }
    
    return MoodAnalysisResult(
        detected_mood=mood,
        suggested_theme=themes.get(mood, themes["Neutral"])
    )

def get_cognitive_map_data_logic() -> CognitiveMapData:
    """
    Returns mock graph data for the 3D Cognitive Map.
    """
    nodes = [
        CognitiveNode(id="1", label="Openness", value=85, group="Trait", color="#FF6B6B"),
        CognitiveNode(id="2", label="Conscientiousness", value=70, group="Trait", color="#4ECDC4"),
        CognitiveNode(id="3", label="Extraversion", value=60, group="Trait", color="#45B7D1"),
        CognitiveNode(id="4", label="Agreeableness", value=75, group="Trait", color="#96CEB4"),
        CognitiveNode(id="5", label="Neuroticism", value=40, group="Trait", color="#FFEEAD"),
        # Skills linked to traits
        CognitiveNode(id="6", label="Creativity", value=90, group="Skill", color="#FFD93D"),
        CognitiveNode(id="7", label="Prototyping", value=80, group="Skill", color="#FF9A8B"),
        CognitiveNode(id="8", label="Leadership", value=65, group="Skill", color="#6C5B7B"),
    ]
    
    edges = [
        CognitiveEdge(source="1", target="6", weight=0.9), # Openness -> Creativity
        CognitiveEdge(source="6", target="7", weight=0.8), # Creativity -> Prototyping
        CognitiveEdge(source="3", target="8", weight=0.7), # Extraversion -> Leadership
        CognitiveEdge(source="2", target="8", weight=0.6), # Conscientiousness -> Leadership
        CognitiveEdge(source="1", target="4", weight=0.4), # Openness - Agreeableness correlation
    ]
    
    return CognitiveMapData(nodes=nodes, edges=edges)

def get_user_history_logic() -> InsightsHistory:
    """
    Returns mock user history.
    """
    return InsightsHistory(entries=[
        HistoryEntry(date="2024-01-15", type="Assessment", summary="Completed Initial Cognitive Assessment. Logic Score: 78%"),
        HistoryEntry(date="2024-01-20", type="CareerCheck", summary="Explored 'UX Designer' path."),
        HistoryEntry(date="2024-02-01", type="BiasFilter", summary="Filtered 'Parental Pressure'. Authentic Logic score increased."),
        HistoryEntry(date="2024-02-10", type="Assessment", summary="Retook Personality Test. Openness increased by 5%.")
    ])

