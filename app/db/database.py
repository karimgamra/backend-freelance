from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

DATABASE_URL = "postgresql://appointment_booking_1u73_user:E14UvpccuxIp33wuLpwsmVaU5PAB6y91@dpg-d2qq7et6ubrc73dp8uo0-a.oregon-postgres.render.com:5432/appointment_booking_1u73?sslmode=require"

engine = create_engine(DATABASE_URL)
sessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()
