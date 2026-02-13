from fastapi.testclient import TestClient
from backend.main import app
from backend.schemas import CognitiveAssessmentInput, PersonalityTraitInput, BiasFilterInput, EvolutionExpectation, CognitiveProfile
import json

client = TestClient(app)

def test_root():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "Welcome to NeuraPath API"}
    print("ROOT: Passed")

def test_cognitive_assessment():
    cognitive_data = {
        "logic_score": 80,
        "creativity_score": 60,
        "emotional_intelligence_score": 70,
        "problem_solving_score": 85
    }
    personality_data = {
        "openness": 75,
        "conscientiousness": 80,
        "extraversion": 50,
        "agreeableness": 60,
        "neuroticism": 40
    }
    
    
    
    payload = {
        "cognitive_data": cognitive_data,
        "personality_data": personality_data
    }

    response = client.post("/api/assessments/cognitive", json=payload)
    if response.status_code != 200:
        print(f"COGNITIVE FAILED: {response.text}")
    assert response.status_code == 200
    data = response.json()
    assert data["dominant_hemisphere"] in ["Left", "Right", "Balanced"]
    print("COGNITIVE ASSESSMENT: Passed")
    return data # Return profile for next step

def test_bias_filter(profile):
    expectations = [
        {"source": "Parental", "expectation_type": "High Income", "intensity": 8}
    ]
    
    payload = {
        "raw_profile": profile,
        "external_expectations": expectations
    }
    
    response = client.post("/api/bias/analyze", json=payload)
    if response.status_code != 200:
        print(f"BIAS FAILED: {response.text}")
    assert response.status_code == 200
    data = response.json()
    assert "bias_impact_score" in data
    print("BIAS FILTER: Passed")
    return data["authentic_profile"]

def test_career_recommendation(authentic_profile):
    payload = {
        "authentic_profile": authentic_profile
    }
    response = client.post("/api/careers/recommend", json=payload)
    if response.status_code != 200:
        print(f"CAREER FAILED: {response.text}")
    assert response.status_code == 200
    data = response.json()
    assert len(data["recommendations"]) > 0
    print("CAREER RECOMMENDATION: Passed")

def test_emotion_analysis():
    payload = {"text_input": "I am feeling very anxious about my career."}
    response = client.post("/api/emotion/analyze", json=payload)
    if response.status_code != 200:
        print(f"EMOTION FAILED: {response.text}")
    assert response.status_code == 200
    data = response.json()
    assert data["detected_mood"] in ["Anxious", "Calm", "Neutral"]
    print("EMOTION ANALYSIS: Passed")

def test_cognitive_map():
    response = client.get("/api/visualizations/cognitive-map")
    if response.status_code != 200:
        print(f"MAP FAILED: {response.text}")
    assert response.status_code == 200
    data = response.json()
    assert len(data["nodes"]) > 0
    assert len(data["edges"]) > 0
    print("COGNITIVE MAP: Passed")

def test_history():
    response = client.get("/api/insights/history")
    if response.status_code != 200:
        print(f"HISTORY FAILED: {response.text}")
    assert response.status_code == 200
    data = response.json()
    assert len(data["entries"]) > 0
    print("HISTORY: Passed")

if __name__ == "__main__":
    print("Running Tests...")
    test_root()
    profile = test_cognitive_assessment()
    auth_profile = test_bias_filter(profile)
    test_career_recommendation(auth_profile)
    test_emotion_analysis()
    test_cognitive_map()
    test_history()
    print("ALL TESTS PASSED")

