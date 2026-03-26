from pydantic import BaseModel, ValidationError
import httpx
import time
import asyncio

MAX_RETRIES = 3
TIMEOUT = 5

   
async def validate_endpoint(endpoint):
    def validate_schema(data, schema_model):
        try:
            schema_model(**data)
            return True
        except ValidationError:
            return False
 
    
    retries = 0

    while retries < MAX_RETRIES:
        try:
            start = time.time()

            async with httpx.AsyncClient(timeout=TIMEOUT) as client:
                response = await client.request(
                    endpoint["method"],
                    endpoint["url"]
                )

            latency = time.time() - start

            success = response.status_code == endpoint["expected_status"]
            schema_valid = True

            if "schema" in endpoint:
                from core.schemas import UserSchema

                schema_map = {
                    "UserSchema": UserSchema
                }

                schema_model = schema_map.get(endpoint["schema"])

                if schema_model:
                    schema_valid = validate_schema(response.json(), schema_model)

            success = success and schema_valid

            return {
                "name": endpoint["name"],
                "url": endpoint["url"],
                "status_code": response.status_code,
                "expected_status": endpoint["expected_status"],
                "latency": round(latency, 3),
                "success": success,
                "retries": retries
            }

        except Exception as e:
            retries += 1
            await asyncio.sleep(0.5 * retries)

    return {
        "name": endpoint["name"],
        "url": endpoint["url"],
        "status_code": None,
        "expected_status": endpoint["expected_status"],
        "latency": None,
        "success": False,
        "retries": retries,
        "error": "Request failed after retries"
    }