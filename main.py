import json
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# --- ЭТАП 1: Загрузка данных ---
# Открываем файл events.json, который лежит в той же папке
with open('events.json', 'r', encoding='utf-8') as file:
    data = json.load(file)

# Создаем DataFrame из списка событий
df = pd.DataFrame(data["events"])

# --- ЭТАП 2: Анализ данных ---
# Выводим в консоль топ-5 самых частых событий (для проверки)
print("Распределение типов событий (топ-5):")
print(df["signature"].value_counts().head())
print("-" * 50)

# --- ЭТАП 3: Визуализация ---
# Настраиваем размер графика (ширина 14, высота 8)
plt.figure(figsize=(14, 8))

# Строим график распределения
sns.countplot(data=df, x="signature", hue="signature", palette="viridis", legend=False)

# Добавляем заголовок и подписи
plt.title("Распределение типов событий безопасности", fontsize=16)
plt.xlabel("Тип события (Signature)", fontsize=12)
plt.ylabel("Количество событий", fontsize=12)

# Поворачиваем подписи оси X на 90 градусов, чтобы они не налезали друг на друга
plt.xticks(rotation=90)

# Автоматически подгоняем отступы, чтобы ничего не обрезалось
plt.tight_layout()

# Показываем график
plt.show()
