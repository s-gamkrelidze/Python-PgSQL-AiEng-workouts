import os
import psycopg
from dotenv import load_dotenv
from practicing.week_2.cleint import get_logger
from psycopg import sql



load_dotenv()
logger = get_logger(__name__)

def get_connection():
    logger.debug("Opening database connection")
    try:
        return psycopg.connect(
            host=os.getenv("DB_HOST"),
            port=os.getenv("DB_PORT"),
            dbname=os.getenv("DB_NAME"),
            user=os.getenv("DB_USER"),
            password=os.getenv("DB_PASSWORD")
        )
    except psycopg.Error:
        logger.exception("Failed to connect to the database")
        raise

def test_connection():
    logger.info("Checking database connection")
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("SELECT version()")
            print(cur.fetchone())
    logger.info("Database connection check completed")



def create_table():
    logger.info("Ensuring weather forecast table exists")
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(
            """
            create table if not exists weather_hourly_forecast (
                                id SERIAL PRIMARY KEY,
                                date TIMESTAMP NOT NULL,
                                max_temp FLOAT,
                                min_temp FLOAT,
                                rain_probability FLOAT,
                                wind_10m FLOAT
                                )
            """
            )

    logger.info("Weather forecast table is ready")

def sql_save(forecast_data):
    create_table()
    with get_connection() as conn:
        with conn.cursor() as cur:
            try:
                for data in forecast_data:
                    cur.execute("""
                        INSERT INTO weather_hourly_forecast
                        (date, max_temp, min_temp, rain_probability, wind_10m)
                        VALUES (%s, %s, %s, %s, %s)
                        ON CONFLICT (date) DO NOTHING

                    """, (
                        data["date"],
                        data["max_temp"],
                        data["min_temp"],
                        data["rain_probability"],
                        data["wind_10m"]
                    ))
            except psycopg.Error:
                logger.exception("Failed while saving forecast entries")
                raise
    logger.info("Saved forecast entries")


def database_check(database_name: str ="weather_hourly_forecast" ,count_dt:bool = True, check_duplicates : bool = False):
    with get_connection() as conn:
            with conn.cursor() as cur:
                if count_dt:
                    try:
                        cur.execute(
                            sql.SQL("""
                            select count(*)
                            from {}
                        """).format(sql.Identifier(database_name))
                        )
                        count_data = cur.fetchall()
                        print(f"Total count: {count_data}")

                    except psycopg.Error:
                        logger.exception(f"Failed count_dt while saving forecast entries")
                        raise

                if check_duplicates:
                    try:
                        cur.execute(
                            sql.SQL("""
                            select count(*), 
                            from {}
                            group by date
                            having count(*)>1
                        """).format(sql.Identifier(database_name)))
                        duplicates = cur.fetchall()
                        print(f"Duplicates count: {duplicates}")

                    except psycopg.Error:
                        logger.exception(f"Failed check_duplicates while saving forecast entries")
                        raise


def get_forcast_by_date(database_name : str, date : str, max_temp:bool=False, average_temp : bool = False ):
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(
                sql.SQL("""
            select * from {}
            where date :: date  = {}
            order by date

            """).format(sql.Identifier(database_name), date))
            retrived_data = cur.fetchall()
    return retrived_data

