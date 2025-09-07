# Установка окружения на Windows

1. Установите Python 3.10+ с https://www.python.org/downloads/
   - Обязательно отметьте «Add to PATH».

2. Создайте виртуальное окружение:
   python -m venv venv
   venv\Scripts\activate

3. Установите зависимости для CPU
    pip install -r env/requirements.txt

4. Установите зависимости для GPU
    pip install -r env/requirements-gpu.txt

5. Установите git