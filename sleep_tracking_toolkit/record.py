from utils import compute_sleep_score, quality_label

class DailySleepRecord:
    def __init__(self, date, segments):
        self.date = date
        self.segments = segments

    #average_quality()  
    def average_quality(self):
        total = 0
        for segment in self.segments:
            quality = segment[1]
            total += quality
        average = total / len(self.segments)
        return round(average, 2)

    #total_duration()
    def total_duration(self):
        total = 0
        for segment in self.segments:
            duration = segment[0]
            total += duration
        return round(total, 2)

    #is_restful(duration_threshold, quality_threshold)
    def is_restful(self, duration_threshold=7, quality_threshold=75):
        for segment in self.segments:
            duration = segment[0]
            quality = segment[1]
            if duration < duration_threshold or quality < quality_threshold:
                return False
        return True

    #average_sleep_score():
    def average_sleep_score(self):
        total = 0
        for segment in self.segments:
            duration = segment[0]
            quality = segment[1]
            score = compute_sleep_score(duration, quality)
            total += score
        average = total / len(self.segments)
        return round(average, 2)
    
    #summary()
    def summary(self):
        return {
            'date': self.date,
            'avg_quality': self.average_quality(),
            'total_duration': self.total_duration(),
            'avg_sleep_score': self.average_sleep_score(),
            'quality_label': quality_label(self.average_sleep_score())
        }



