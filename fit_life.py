print('Здравствуйте! Укажите пожалуйста ваши данные.')

user_name = input('Введите имя: ') 
user_age = int(input('Укажите ваш возраст: '))
user_weight = float(input('Укажите ваш вес (в кг, пример: 81.6): '))
user_height = float(input('Укажите ваш рост (в метрах, пример: 1.92): '))

bmi = user_weight / (user_height ** 2) 
water_ml = user_weight * 30 
water_l = water_ml / 1000 

print(f'Отчет для пользователя: {user_name} ({user_age} г.)')
print(f'Твой Индекс Массы Тела: {round(bmi, 1)}')
print(f'Рекомендуемая норма воды: {round(water_l, 1)} л. в день\n')
print('Расчет окончен. Будьте здоровы! ')