import requests

from config import (
    ZAPI_INSTANCE_ID,
    ZAPI_TOKEN
)

def send_message(
    phone: str,
    name: str
):

    url = (
        f"https://api.z-api.io/"
        f"instances/{ZAPI_INSTANCE_ID}"
        f"/token/{ZAPI_TOKEN}"
        f"/send-text"
    )

    payload = {
        "phone": phone,
        "message": f"Olá, {name} tudo bem com você?"
    }

    response = requests.post(
        url,
        json=payload,
        timeout=30
    )

    response.raise_for_status()

    return response.json()