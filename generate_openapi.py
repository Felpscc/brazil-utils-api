import json
from main import app

# Generate the OpenAPI schema
openapi_data = app.openapi()

# Save to file
with open("openapi.json", "w") as f:
    json.dump(openapi_data, f, indent=2)

print("openapi.json generated successfully!")
