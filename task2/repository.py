import asyncpg


class CallRecordRepository:
    """
    Repository class to interact with call_records table
    """

    def __init__(self, db_url: str):
        self.db_url = db_url

    async def save(self, call_data: dict):
        """
        Save a customer call interaction into the database
        """

        conn = await asyncpg.connect(self.db_url)

        query = """
        INSERT INTO call_records(
            customer_phone,
            channel,
            transcript,
            ai_response,
            outcome,
            confidence_score,
            csat_score,
            duration
        )
        VALUES($1,$2,$3,$4,$5,$6,$7,$8)
        """

        await conn.execute(
            query,
            call_data["customer_phone"],
            call_data["channel"],
            call_data["transcript"],
            call_data["ai_response"],
            call_data["outcome"],
            call_data["confidence_score"],
            call_data.get("csat_score"),
            call_data["duration"]
        )

        await conn.close()

    async def get_recent(self, phone: str, limit: int = 5) -> list:
        """
        Get recent call records for a specific customer phone number
        """

        conn = await asyncpg.connect(self.db_url)

        query = """
        SELECT *
        FROM call_records
        WHERE customer_phone = $1
        ORDER BY timestamp DESC
        LIMIT $2
        """

        rows = await conn.fetch(query, phone, limit)

        await conn.close()

        return [dict(row) for row in rows]


# --------------------------------------------------
# Analytics Query
# --------------------------------------------------

async def get_lowest_resolution_intents(conn):
    """
    Returns top 5 intent types with lowest resolution rate
    in the last 7 days along with average CSAT score
    """

    query = """
    SELECT
        transcript AS intent,
        COUNT(*) FILTER (WHERE outcome = 'resolved')::float / COUNT(*) AS resolution_rate,
        AVG(csat_score) AS avg_csat
    FROM call_records
    WHERE timestamp >= NOW() - INTERVAL '7 days'
    GROUP BY transcript
    ORDER BY resolution_rate ASC
    LIMIT 5
    """

    rows = await conn.fetch(query)

    return [dict(row) for row in rows]