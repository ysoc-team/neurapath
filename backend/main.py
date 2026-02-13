from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="NeuraPath API", description="Backend for NeuraPath career guidance platform")

# CORS configuration
origins = [
    "http://localhost:5173", # Vite default port
    "http://localhost:3000",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

from .schemas import (
    CognitiveAssessmentInput, PersonalityTraitInput, CognitiveProfile,
    BiasFilterInput, BiasAnalysisResult, CareerRecommendationRequest, CareerListResponse,
    PortfolioRequest, PortfolioResponse, MoodInput, MoodAnalysisResult, CognitiveMapData, InsightsHistory
)
from .logic import (
    calculate_cognitive_profile, analyze_bias, recommend_careers_logic, generate_mock_portfolio,
    analyze_mood_logic, get_cognitive_map_data_logic, get_user_history_logic
)

@app.get("/")
async def root():
    return {"message": "Welcome to NeuraPath API"}

@app.get("/health")
async def health_check():
    return {"status": "healthy"}

# --- Endpoints ---

@app.post("/api/assessments/cognitive", response_model=CognitiveProfile)
async def submit_cognitive_assessment(
    cognitive_data: CognitiveAssessmentInput,
    personality_data: PersonalityTraitInput
):
    """
    Combines cognitive scores and personality traits to generate a profile.
    """
    return calculate_cognitive_profile(cognitive_data, personality_data)

@app.post("/api/bias/analyze", response_model=BiasAnalysisResult)
async def analyze_bias_endpoint(input_data: BiasFilterInput):
    """
    Applies the Bias Filter Engine (mock logic) to separate authentic self from external pressures.
    """
    return analyze_bias(input_data)

@app.post("/api/careers/recommend", response_model=CareerListResponse)
async def get_career_recommendations(request: CareerRecommendationRequest):
    """
    Generates career recommendations based on the authentic profile (mock ML).
    """
    result = recommend_careers_logic(request.authentic_profile)
    return result

@app.post("/api/portfolio/generate", response_model=PortfolioResponse)
async def create_portfolio_endpoint(request: PortfolioRequest):
    """
    """
    return generate_mock_portfolio(request.user_name, request.career_path)

@app.post("/api/emotion/analyze", response_model=MoodAnalysisResult)
async def analyze_emotion_endpoint(input_data: MoodInput):
    """
    Analyzes input text or selection to determine mood and UI theme.
    """
    return analyze_mood_logic(input_data)

@app.get("/api/visualizations/cognitive-map", response_model=CognitiveMapData)
async def get_cognitive_map():
    """
    Returns data for the 3D Cognitive Map visualization.
    """
    return get_cognitive_map_data_logic()

@app.get("/api/insights/history", response_model=InsightsHistory)
async def get_history():
    """
    Returns user activity history and insights.
    """
    return get_user_history_logic()

