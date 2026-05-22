import time
import pandas as pd
from sqlalchemy import create_engine

DATABASE_URL = (
    "mysql+mysqlconnector://"
    "my_user:my_password@localhost:3306/my_database"
)

max_attempts = 10
attempt = 0

while attempt < max_attempts:
    try:
        print(f"Спроба {attempt + 1}/{max_attempts}")

        engine = create_engine(DATABASE_URL)

        query = "SELECT * FROM titanic"

        df = pd.read_sql(query, engine)

        print("\nТаблиця успішно завантажена:")
        print(df)

        print("\nРозмір:")
        print(df.shape)

        break

    except Exception as e:
        print(f"Помилка: {e}")

        attempt += 1

        if attempt < max_attempts:
            print("Очікування 10 секунд...")
            time.sleep(10)
        else:
            print("Не вдалося підключитися до бази.")