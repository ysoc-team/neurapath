export interface CognitiveAssessmentInput {
    logic_score: number;
    creativity_score: number;
    emotional_intelligence_score: number;
    problem_solving_score: number;
}

export interface PersonalityTraitInput {
    openness: number;
    conscientiousness: number;
    extraversion: number;
    agreeableness: number;
    neuroticism: number;
}

export interface CognitiveProfile {
    cognitive_scores: CognitiveAssessmentInput;
    personality_traits: PersonalityTraitInput;
    dominant_hemisphere: "Left" | "Right" | "Balanced";
}

export interface MoodInput {
    text_input?: string;
    selected_emotion?: string;
}

export interface MoodAnalysisResult {
    detected_mood: string;
    suggested_theme: {
        primary: string;
        bg: string;
        accent: string;
    };
}

export interface CognitiveNode {
    id: string;
    label: string;
    value: number;
    group: string;
    color: string;
}

export interface CognitiveEdge {
    source: string;
    target: string;
    weight: number;
}

export interface CognitiveMapData {
    nodes: CognitiveNode[];
    edges: CognitiveEdge[];
}

export interface HistoryEntry {
    date: string;
    type: string;
    summary: string;
}

export interface InsightsHistory {
    entries: HistoryEntry[];
}

export interface CareerRecommendation {
    title: string;
    match_percentage: number;
    description: string;
    required_skills: string[];
    salary_range: string;
    rationale: string;
}

export interface CareerListResponse {
    recommendations: CareerRecommendation[];
}

export interface PortfolioResponse {
    portfolio_url: string;
    template_type: string;
}
