from sqlalchemy import create_engine, text

DATABASE_URL = "postgresql+psycopg2://postgres:password@localhost:5433/fraudml_db"

engine = create_engine(DATABASE_URL)

try:
    with engine.connect() as connection:
        result = connection.execute(text("SELECT current_database()"))
        print("Connected successfully!")
        print("Database:", result.scalar())

except Exception as e:
    print("Connection failed:", e)