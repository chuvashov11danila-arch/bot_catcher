from detector import detect
from generator import generate_world
def main():
    player, truth = generate_world()
    results = []
    for name, events in player.items():
        score, flag = detect(events)   
        if score >= 60:
            decision = "БАН"
        elif score > 0:
            decision = "ВНИМАНИЕ"
        else:
            decision = "ЧИСТО"
        
        results.append({
            "name": name,
            "score": score,
            "decision": decision,
            "flags": flag
        })
        
        print(f"[{decision}] {name}: score={score}, flags={flag}")
    banned = [r["name"] for r in results if r["decision"] == "БАН"]
    banned_set = set(banned)

    real_bots = {name for name, who in truth.items() if who == "bot"}
    caught_bots = banned_set & real_bots
    precision = len(caught_bots) / len(banned_set) if banned_set else 0
    recall = len(caught_bots) / len(real_bots) if real_bots else 0

    print(f"\nТочность: {precision:.0%}")
    print(f"Отзыв: {recall:.0%}")

if __name__ == "__main__":
    main()