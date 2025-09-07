# Урок 01. Введение в LLM

## 🎯 Цели урока

К концу урока вы сможете:
- Понять, что такое LLM и где они применяются
- Запустить малую модель и сгенерировать текст
- Различать поведение моделей на русском и английском языках

## 📌 План урока (60 минут)

- **10 мин** — Теория: LM vs LLM, трансформеры, галлюцинации
- **15 мин** — Установка зависимостей (Transformers)
- **20 мин** — Первая генерация с pipeline(text-generation)
- **15 мин** — RU/EN подсказки и анализ различий

## Мини-теория: ключевые понятия

**LM vs LLM:**
- **LM (Language Model)** — любая модель, предсказывающая следующее слово в тексте
- **LLM (Large Language Model)** — языковая модель с большим количеством параметров (обычно >1B), обученная на огромных текстовых корпусах

**Трансформеры (очень кратко):**
Архитектура нейронных сетей, основанная на механизме внимания (attention). Позволяет модели «обращать внимание» на разные части входного текста при генерации ответа.

**Галлюцинации, knowledge cutoff:**
- **Галлюцинации** — когда модель выдает правдоподобную, но фактически неверную информацию
- **Knowledge cutoff** — дата, до которой модель обучалась на данных (модель не знает событий после этой даты)

**Prompt (входная подсказка):**
Текст, который мы даём модели в качестве «затравки» для генерации. От качества промпта сильно зависит качество ответа.

## 🧑‍💻 Практика: пошаговая работа

### Шаг 1: Установка зависимостей (Transformers)

Первым делом установим необходимые библиотеки. В ноутбуке выполните:

```python
# Установка зависимостей (раскомментируйте при первом запуске)
# !pip install transformers torch accelerate
```

👉 **Дайте ученику сделать самостоятельно:** убедиться, что все библиотеки установлены

### Шаг 2: Pipeline(text-generation) и первая генерация

Начнём с простейшего способа генерации текста:

```python
from transformers import pipeline
import torch

# Проверим доступность CUDA
device = 0 if torch.cuda.is_available() else -1
print(f"Используем устройство: {'GPU' if device == 0 else 'CPU'}")

# Создаём пайплайн для генерации текста
# На CPU рекомендуется distilgpt2 (быстрая малая модель)
generator = pipeline(
    "text-generation", 
    model="distilgpt2",
    device=device
)

print("Модель загружена!")
```

### Шаг 3: RU/EN подсказки и наблюдение различий

**Полный код с комментариями:**

```python
# Тестируем генерацию на разных языках
prompts = [
    # Английские промпты
    "The future of artificial intelligence is",
    "In the next 10 years, technology will",
    "The most important skill for a programmer is",
    
    # Русские промпты  
    "Будущее искусственного интеллекта",
    "В ближайшие 10 лет технологии будут",
    "Самый важный навык программиста это"
]

print("=" * 60)
print("СРАВНЕНИЕ ГЕНЕРАЦИИ НА РАЗНЫХ ЯЗЫКАХ")
print("=" * 60)

results = []

for i, prompt in enumerate(prompts, 1):
    print(f"\n🔸 Промпт {i}: '{prompt}'")
    print("-" * 50)
    
    # Генерируем текст
    generated = generator(
        prompt, 
        max_new_tokens=50,  # Ограничиваем длину
        num_return_sequences=1,
        temperature=0.7,    # Контролируем креативность
        pad_token_id=generator.tokenizer.eos_token_id
    )
    
    # Извлекаем сгенерированную часть (убираем исходный промпт)
    full_text = generated[0]['generated_text']
    generated_part = full_text[len(prompt):].strip()
    
    print(f"📝 Результат: {generated_part}")
    
    # Сохраняем для анализа
    results.append({
        'prompt': prompt,
        'language': 'EN' if i <= 3 else 'RU',
        'generated': generated_part,
        'full_text': full_text
    })

# Анализируем результаты
print("\n" + "=" * 60)
print("АНАЛИЗ РЕЗУЛЬТАТОВ")
print("=" * 60)

en_results = [r for r in results if r['language'] == 'EN']
ru_results = [r for r in results if r['language'] == 'RU']

print(f"\n📊 Английские генерации ({len(en_results)}):")
for r in en_results:
    print(f"   • Качество: {'хорошее' if len(r['generated']) > 20 else 'короткое'}")
    print(f"     Связность: {'да' if '.' in r['generated'] else 'фрагментарно'}")

print(f"\n📊 Русские генерации ({len(ru_results)}):")
for r in ru_results:
    print(f"   • Качество: {'хорошее' if len(r['generated']) > 10 else 'плохое'}")
    print(f"     Язык: {'русский' if any(ord(c) > 127 for c in r['generated']) else 'латиница'}")

print(f"\n💡 Наблюдения:")
print("   • Модель distilgpt2 лучше работает с английским")
print("   • Русские промпты могут давать смешанный результат")
print("   • Для русского языка нужны специализированные модели")
```

👉 **Дайте ученику сделать самостоятельно:** проанализировать различия в качестве генерации

### Дополнительно: CPU vs GPU варианты

**Для GPU (если доступно):**
```python
# GPU версия с большей моделью
# Раскомментируйте, если у вас есть GPU с >4GB памяти
'''
generator_large = pipeline(
    "text-generation",
    model="microsoft/DialoGPT-small",  # Чуть больше модель
    device=0,
    torch_dtype=torch.float16  # Экономим память
)
'''
```

**Для CPU (оптимизация):**
```python
# CPU оптимизация - используем квантованную модель
import torch
print(f"Доступные ядра CPU: {torch.get_num_threads()}")

# Настраиваем количество потоков для ускорения на CPU
torch.set_num_threads(4)
```

## Итоги урока

✅ **Что освоили:**
- Понимание концепции языковых моделей (LM vs LLM)
- Практические навыки работы с библиотекой Transformers
- Опыт генерации текста с помощью pipeline
- Наблюдение различий в качестве работы с разными языками

✅ **Ключевые инсайты:**
- Малые модели (distilgpt2) хорошо работают на CPU
- Английский язык обычно даёт лучшие результаты
- Качество генерации зависит от размера модели и языка обучения
- Промпт сильно влияет на результат

✅ **Технические навыки:**
- Установка и настройка Transformers
- Создание text-generation pipeline
- Управление параметрами генерации (temperature, max_tokens)
- Анализ и сравнение результатов

## 🔄 Связи с другими уроками

**Предыдущий урок:** [Урок 00. Знакомство с Cursor IDE](../00_cursor_intro/lesson.md)
- Применяем навыки Cursor Chat для анализа кода и результатов
- Используем автодополнение для быстрого написания Python кода

**Следующий урок:** [Урок 02. Генерация и параметры выборки](../02_sampling/lesson.md)
- Углубимся в параметры генерации (temperature, top-k, top-p)
- Изучим различные стратегии генерации (greedy, beam search)
- Научимся контролировать качество и разнообразие результатов

## 🔗 Материалы для изучения

**Основные:**
- [HF — Transformers (Text Generation)](https://huggingface.co/docs/transformers) — Документация по настройке генерации.

**Дополнительные:**
- [Hugging Face Model Hub](https://huggingface.co/models) — Каталог предобученных моделей
- [Transformers Quick Tour](https://huggingface.co/docs/transformers/quicktour) — Быстрое знакомство с библиотекой
- [What are Large Language Models?](https://en.wikipedia.org/wiki/Large_language_model) — Википедия о LLM (англ.)
