from utils import compute_sleep_score

# Calculate the average duration across all segments
def overall_average_duration(records):
    if not records:
        return 0
    total_duration = 0
    total_segments = 0
    for record in records:
        for duration, _ in record.segments:
            total_duration += duration
            total_segments += 1
    return round(total_duration / total_segments, 2) if total_segments > 0 else 0


# Return the date with the highest average sleep score
def best_sleep_day(records):
    if not records:
        return None
    best_score = -1
    best_date = None
    for record in records:
        score = record.average_sleep_score()
        if score > best_score:
            best_score = score
            best_date = record.date
    return best_date


# Return dates where any segment duration is below the threshold
def detect_under_sleep_days(records, threshold):
    under_sleep_days = []
    for record in records:
        for duration, _ in record.segments:
            if duration < threshold:
                under_sleep_days.append(record.date)
                break  # avoid duplicate dates
    return under_sleep_days


# Check if there is a spike (big difference) between consecutive durations
def detect_spike(durations, *, threshold=2):
    for i in range(len(durations) - 1):
        if abs(durations[i] - durations[i + 1]) >= threshold:
            return True
    return False


# Show the trend of sleep duration: up, down, or same
def duration_trend(durations):
    trend = []
    for i in range(1, len(durations)):
        if durations[i] > durations[i - 1]:
            trend.append("up")
        elif durations[i] < durations[i - 1]:
            trend.append("down")
        else:
            trend.append("same")
    return trend


# Calculate the average sleep score across all segments in all records
def average_sleep_score_across_days(records):
    total_score = 0
    total_segments = 0
    for record in records:
        for duration, quality in record.segments:
            total_score += compute_sleep_score(duration, quality)
            total_segments += 1
    return round(total_score / total_segments, 2) if total_segments > 0 else 0
