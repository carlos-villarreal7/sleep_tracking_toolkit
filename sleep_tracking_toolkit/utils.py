def quality_label(score):
    #Convert numeric sleep quality score to descriptive label. 

    #Parameters:score (float or int): Sleep score on a 0–100 scale.

    #Returns:str: One of 'Excellent', 'Good', 'Fair', or 'Poor' based on the score thresholds.

    if score >= 85:
        return "Excellent"
    elif score >= 70:
        return "Good"
    elif score >= 50:
        return "Fair"
    else:
        return "Poor"

def normalize_quality(score, current_max=100):
# Normalize a sleep quality score to a 0-100 scale based on the current maximum possible score.
    normalized = (score / current_max) * 100
    return round(normalized, 2)

def compute_sleep_score(duration, quality_score):
#Compute overall sleep score based on duration and quality score.
    duration_score = min(duration / 8.0, 1.0) * 60
    total_score = duration_score + quality_score * 0.4
    return round(min(total_score, 100), 2)

