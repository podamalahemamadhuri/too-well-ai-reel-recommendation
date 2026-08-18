from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity


class TechReelsRecommender:

    def __init__(self):
        self.model = SentenceTransformer("all-MiniLM-L6-v2")

    def create_reel_text(self, reel):
        return f"{reel['title']}. {reel['content']}"

    def analyze_interest(self, watched_reels):
        texts = [self.create_reel_text(reel) for reel in watched_reels]

        embeddings = self.model.encode(texts)

        combined_embedding = embeddings.mean(axis=0)

        interest_profiles = {
            "Software Engineering": (
                "software development programming coding debugging "
                "building applications developer workflow engineering career"
            ),
            "Artificial Intelligence": (
                "artificial intelligence machine learning AI models "
                "data science neural networks intelligent applications"
            ),
            "Programming and Problem Solving": (
                "programming coding algorithms data structures "
                "coding interviews problem solving software development"
            ),
            "Technology and Developer Tools": (
                "technology gadgets laptops computers programming "
                "developer tools software engineering"
            ),
            "Cybersecurity": (
                "cybersecurity ethical hacking web security "
                "vulnerabilities authentication data protection"
            ),
            "Cloud and Deployment": (
                "cloud computing deployment servers scalable applications "
                "AWS infrastructure DevOps"
            )
        }

        profile_names = list(interest_profiles.keys())
        profile_texts = list(interest_profiles.values())

        profile_embeddings = self.model.encode(profile_texts)

        similarities = cosine_similarity(
            [combined_embedding],
            profile_embeddings
        )[0]

        best_index = similarities.argmax()

        interest = profile_names[best_index]
        confidence_score = float(similarities[best_index])

        if confidence_score >= 0.55:
            confidence = "High"
        elif confidence_score >= 0.35:
            confidence = "Medium"
        else:
            confidence = "Low"

        return {
            "interest": interest,
            "confidence": confidence,
            "score": confidence_score
        }

    def recommend(self, watched_reels, candidates):
        analysis = self.analyze_interest(watched_reels)

        safe_candidates = [
            reel for reel in candidates
            if not reel.get("is_hype", False)
        ]

        watched_text = " ".join(
            self.create_reel_text(reel)
            for reel in watched_reels
        )

        candidate_texts = [
            f"{reel['title']}. {reel['description']}"
            for reel in safe_candidates
        ]

        watched_embedding = self.model.encode([watched_text])

        candidate_embeddings = self.model.encode(candidate_texts)

        similarities = cosine_similarity(
            watched_embedding,
            candidate_embeddings
        )[0]

        best_index = similarities.argmax()

        recommendation = safe_candidates[best_index]

        evidence = ", ".join(
            reel["title"]
            for reel in watched_reels
        )

        return {
            "current_reel": watched_reels[-1]["title"],
            "interest_detected": analysis["interest"],
            "why": (
                f"The student interacted with multiple Reels including "
                f"{evidence}. Together these indicate a broader interest "
                f"in {analysis['interest']} rather than simple keyword matching."
            ),
            "recommended_reel": recommendation["title"],
            "category": recommendation["category"],
            "why_recommendation": (
                f"This recommendation is semantically related to the student's "
                f"broader interest in {analysis['interest']} and provides "
                f"educational value."
            ),
            "difficulty": recommendation["difficulty"],
            "confidence": analysis["confidence"]
        }