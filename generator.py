import random as r
def make_human_events(name, count_actions = 200):
    events = []
    variabl_time = 0.0
    for i in range(count_actions):
        variabl_time += r.uniform(1.0, 15.0)
        if r.random() <= 0.05:
            status = 'Ошибка'
        else:
            status = 'Успех'
        event_dictionary = {'user_id': name,
                            'time': round(variabl_time, 2),
                            'action':'click',
                            'status': status
                        }
        events.append(event_dictionary)
    return events
def make_bot_events(name, count_actions = 200):
    events_bot = []
    variabl_time_bot = 0.0
    for i in range(count_actions):
        variabl_time_bot += 0.5 + r.uniform(-0.01, 0.01)
        status = 'Успешно'
        event_dictionary = {'user_id': name,
                            'time': round(variabl_time_bot, 2),
                            'action':'click',
                            'status': status
                           }
        events_bot.append(event_dictionary)
    return events_bot
def generate_world(count_users=10, bot_share=0.4, seed=42):
    r.seed(seed)
    player = {}
    results = {}
    for i in range(count_users):
        uid = f'user_{i:03d}'
        if r.random() < bot_share:
            events_list = make_bot_events(uid)
            results[uid] = 'bot'
        else:
            events_list = make_human_events(uid)
            results[uid] = 'human'
        player[uid] = events_list
    return player, results            
    

if __name__ == "__main__":
    name = input('Введите имя:')
    result = make_human_events(name, 200)
    result_bot = make_bot_events(name, 200)
    result_word = generate_world(count_users=10, bot_share=0.4, seed=42)