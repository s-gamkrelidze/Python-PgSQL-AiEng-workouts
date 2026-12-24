from practicing.week_2.database import test_connection, sql_save, database_check
from practicing.week_2.wheather import get_weather, validation, forecast_weather_parse
from practicing.week_2.cleint import get_logger


logger = get_logger(__name__)

def main():
    logger.info("Starting weather forecast pipeline")
    response = get_weather()

    logger.info("Parsing weather forecast response")
    forecast_data = forecast_weather_parse(response) #type: ignore

    if forecast_data is None:
        raise

    logger.info("Validating forecast data")
    validation(forecast_data)

    logger.info("Saving forecast data")
    sql_save(forecast_data)
    logger.info("Weather forecast pipeline completed")






if __name__=="__main__":
    main()
    database_check()