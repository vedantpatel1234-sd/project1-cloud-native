from azure.storage.blob import BlobServiceClient
import pandas as pd
import io
import json
import os

def process_nutritional_data_from_azurite():
    connect_str = "UseDevelopmentStorage=true;"

    blob_service_client = BlobServiceClient.from_connection_string(connect_str)

    try:
        blob_service_client.create_container('datasets')
        print("Container created!")
    except Exception:
        print("Container already exists")

    container_client = blob_service_client.get_container_client('datasets')
    with open('All_Diets.csv', 'rb') as f:
        container_client.upload_blob('All_Diets.csv', f, overwrite=True)
    print("CSV uploaded to Azurite!")

    blob_client = container_client.get_blob_client('All_Diets.csv')
    stream = blob_client.download_blob().readall()
    df = pd.read_csv(io.BytesIO(stream))

    avg_macros = df.groupby('Diet_type')[['Protein(g)', 'Carbs(g)', 'Fat(g)']].mean()
    print("\n=== Average Macros from Azurite ===")
    print(avg_macros)

    os.makedirs('simulated_nosql', exist_ok=True)
    result = avg_macros.reset_index().to_dict(orient='records')
    with open('simulated_nosql/results.json', 'w') as f:
        json.dump(result, f, indent=2)

    print("\nResults saved to simulated_nosql/results.json")
    return "Data processed and stored successfully."

print(process_nutritional_data_from_azurite())
