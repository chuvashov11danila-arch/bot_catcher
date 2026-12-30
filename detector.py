import statistics as s
from generator import make_human_events, make_bot_events
def interval_std(events):
    times = [ i['time']for i in events]
    pairs = list(zip(times, times[1:]))
    intervals = []
    for i, j in zip(times, times[1:]):
        intervals.append(j - i)
    if len(intervals) < 3:
        return 999
    else:
        return s.pstdev(intervals)
def detect(events):
    score = 0
    flag = []
    std = interval_std(events)
    if std < 0.1: #идеальные интервалы
        score += 60
        flag.append(f"std={std:.3f}")
    error = [i for i in events if i['status'] == 'Ошибка']
    if len(error) == 0 and len(events) > 100: #ни одной ошибки
        score += 20
        flag.append("нет ошибок")
    all_time = events[-1]['time'] - events[0]['time']
    if all_time > 0: #нереальная активность и зашита от 0
        action_time = len(events) / (all_time / 3600)
        if action_time >= 3600:
            score += 20
            flag.append("нереальная активность")
    return score, flag
events_bot = make_bot_events("test_bot", 200)
events = make_human_events("test_user", 200)
print("std человека:", detect(events))
print("std бота:", detect(events_bot))