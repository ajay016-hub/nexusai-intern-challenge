import asyncio
from repository import CallRecordRepository


async def main():

    repo = CallRecordRepository(
        "postgresql://user:password@localhost:5432/support_db"
    )

    data = {
        "customer_phone": "9876543210",
        "channel": "chat",
        "transcript": "internet not working",
        "ai_response": "Please restart your router",
        "outcome": "resolved",
        "confidence_score": 0.87,
        "csat_score": 5,
        "duration": 120
    }

    await repo.save(data)

    recent = await repo.get_recent("9876543210")

    print(recent)


asyncio.run(main())