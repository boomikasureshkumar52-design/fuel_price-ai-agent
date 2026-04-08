from fastapi import FastAPI
from google.cloud import bigquery

app = FastAPI()

def get_fuel_data():
    client = bigquery.Client()

    query = """
    SELECT country, petrol_usd_liter, diesel_usd_liter
    FROM `mystic-planet-492412-12.petrol.fuel_prices`
    LIMIT 10
    """

    results = client.query(query)

    data = []
    for row in results:
        data.append({
            "country": row.country,
            "petrol": row.petrol_usd_liter,
            "diesel": row.diesel_usd_liter
        })

    return data


@app.get("/")
def home():
    return {"message": "Fuel Price AI Agent is running 🚀"}


@app.get("/fuel")
def fuel_prices():
    return get_fuel_data()
