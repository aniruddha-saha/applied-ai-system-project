from recommender import recommend_songs
from evaluation import reliability_score
from bias import detect_bias
from diversity import diversify_recommendations
from critique import system_critique

from logger import log_run   # add at top


def run_pipeline(user_prefs, songs, k=5):
    recommendations = recommend_songs(user_prefs, songs, k=k)

    confidence = reliability_score([r[0] for r in recommendations])
    bias_msg = detect_bias([r[0] for r in recommendations])

    if "bias" in bias_msg.lower():
        recommendations = diversify_recommendations(recommendations, k=k)

    confidence = reliability_score([r[0] for r in recommendations])
    critique = system_critique(confidence, bias_msg)

    result = {
        "recommendations": recommendations,
        "confidence": confidence,
        "bias": bias_msg,
        "critique": critique
    }

    log_run(user_prefs, result)

    return result