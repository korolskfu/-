print("\n\n=== Часть 2: Линейные алгоритмы ===")

print("--- Расчет стоимости покупки ---")
price_per_kg = float(input("Введите цену за 1 кг товара (руб): "))
weight = float(input("Введите вес товара (кг): "))

total_cost = price_per_kg * weight
discount = total_cost * 0.1 
final_cost = total_cost - discount

print(f"\nРезультаты расчета:")
print(f"Стоимость без скидки: {total_cost:.2f} руб.")
print(f"Скидка (10%): {discount:.2f} руб.")
print(f"Итоговая стоимость: {final_cost:.2f} руб.")

print("\n--- Конвертер температур ---")
celsius = float(input("Введите температуру в градусах Цельсия: "))

fahrenheit = celsius * 9/5 + 32
kelvin = celsius + 273.15

print(f"{celsius}°C = {fahrenheit:.2f}°F")
print(f"{celsius}°C = {kelvin:.2f}K")