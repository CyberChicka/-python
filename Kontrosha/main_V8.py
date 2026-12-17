#               Программа должна:
# Прочитать данные из файла V_8_data.json;
# Обработать данные в соответствии с заданием;
# Записать результат в файл result.json.
#                  Задание
# 1. Посчитать количество мероприятий по каждому типу (Conference, Workshop, Hackathon, Meetup, Seminar) и отдельно по каждому статусу (Completed, Scheduled, Canceled);
# 2. Для каждого города рассчитать выручку по завершенным (Completed) мероприятиям: стоимость билета (ticket_price), умноженная на количество участников. Вывести город с наибольшей выручкой и сумму;
# 3. Найти участника (участников), посетившего наибольшее количество завершенных мероприятий. Вывести имя и количество посещенных мероприятий;
# 4. Для каждого организатора (organizer) посчитать количество проведенных им завершенных мероприятий и суммарное число участников на них;
# 5. Записать результаты в файл result.json.
#                 Примечание
# event_id — приватный атрибут класса.
# В статистике посещаемости (пункты 3 и 5) наблюдаются только завершенные мероприятия.

import json

class Deal:
    def __init__(self):
        with open('V_8_data.json', encoding='utf-8') as json_file:
            self.data = json.load(json_file)
        self.result = {}

        self.__event_id = [deal['event_id'] for deal in self.data]

    def z_1(self):
        num_event_type = {}
        num_status_type = {}
        for deal in self.data:
            event_type = deal['event_type']
            status_type = deal['status']
            if event_type not in num_event_type:
                num_event_type[event_type] = 0
            num_event_type[event_type] += 1
            if status_type not in num_status_type:
                num_status_type[status_type] = 0
            num_status_type[status_type] += 1
        print(num_event_type)
        print(num_status_type)
        self.result['event_type'] = num_event_type
        self.result['status'] = num_status_type

    def z_2(self):
        city_totals = {}
        for deal in self.data:
            if deal["status"] == "Completed":
                t_price = deal["ticket_price"]
                p_participants = deal["participants"]
                t_city = deal["city"]

                num = t_price * len(p_participants)

                if t_city not in city_totals:
                    city_totals[t_city] = 0
                city_totals[t_city] += num

        best_city = max(city_totals, key=city_totals.get)
        print(best_city)
        print(city_totals[best_city])

        self.result['city_totals'] = city_totals
        self.result['best_city'] = {
            "b_city": best_city,
            "t_price": city_totals[best_city]
        }

    def z_3(self):
        total_person = {}
        for deal in self.data:
            if deal["status"] == "Completed":
                p_participants = deal["participants"]
                for i in range(len(p_participants)):
                    if p_participants[i] not in total_person:
                        total_person[p_participants[i]] = 0
                    total_person[p_participants[i]] += 1

        best_num = max(total_person.values())
        best_t_person = {}
        for name in total_person:
            if total_person[name] == best_num:
                best_t_person[name] = best_num

        print(best_t_person)
        self.result['best_total_person'] = best_t_person

    def z_4(self):
        num_organizer_seats = {}
        for deal in self.data:
            if deal["status"] == "Completed":
                p_organizer = deal["organizer"]
                p_participants = deal["participants"]
                if p_organizer not in num_organizer_seats:
                    num_organizer_seats[p_organizer] = {
                        "num_events": 0,
                        "num_participants": 0
                    }
                num_organizer_seats[p_organizer]["num_events"] += 1
                num_organizer_seats[p_organizer]["num_participants"] += len(p_participants)

        print(num_organizer_seats)
        self.result['organizers'] = num_organizer_seats

    def save_result(self):
        with open("result.json", "w", encoding="utf-8") as file:
            json.dump(self.result, file, ensure_ascii=False, indent=4)


a = Deal()
a.z_1()
a.z_2()
a.z_3()
a.z_4()
a.save_result()
