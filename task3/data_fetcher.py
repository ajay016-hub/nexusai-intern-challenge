import asyncio
import random
import time
from dataclasses import dataclass


# -----------------------------
# Customer Context Dataclass
# -----------------------------
@dataclass
class CustomerContext:
    crm_data: dict
    billing_data: dict
    ticket_history: dict
    data_complete: bool
    fetch_time_ms: float


# -----------------------------
# Mock CRM Service
# -----------------------------
async def fetch_crm(phone):

    await asyncio.sleep(random.uniform(0.2, 0.4))

    return {
        "phone": phone,
        "name": "Ajay",
        "plan": "Premium",
        "vip": True
    }


# -----------------------------
# Mock Billing Service
# -----------------------------
async def fetch_billing(phone):

    await asyncio.sleep(random.uniform(0.15, 0.35))

    # 10% chance of failure
    if random.random() < 0.1:
        raise TimeoutError("Billing service timeout")

    return {
        "payment_status": "paid",
        "balance": 0
    }


# -----------------------------
# Mock Ticket History
# -----------------------------
async def fetch_tickets(phone):

    await asyncio.sleep(random.uniform(0.1, 0.3))

    return {
        "last_complaints": [
            "slow internet",
            "router issue"
        ]
    }


# -----------------------------
# Sequential Fetch
# -----------------------------
async def fetch_sequential(phone):

    start = time.time()

    crm = await fetch_crm(phone)
    billing = await fetch_billing(phone)
    tickets = await fetch_tickets(phone)

    end = time.time()

    return CustomerContext(
        crm_data=crm,
        billing_data=billing,
        ticket_history=tickets,
        data_complete=True,
        fetch_time_ms=(end - start) * 1000
    )


# -----------------------------
# Parallel Fetch
# -----------------------------
async def fetch_parallel(phone):

    start = time.time()

    results = await asyncio.gather(
        fetch_crm(phone),
        fetch_billing(phone),
        fetch_tickets(phone),
        return_exceptions=True
    )

    crm, billing, tickets = results

    data_complete = True

    if isinstance(billing, Exception):
        billing = None
        data_complete = False

    end = time.time()

    return CustomerContext(
        crm_data=crm,
        billing_data=billing,
        ticket_history=tickets,
        data_complete=data_complete,
        fetch_time_ms=(end - start) * 1000
    )


# -----------------------------
# Test Function
# -----------------------------
async def main():

    phone = "9876543210"

    print("\nSequential Fetch:")
    seq = await fetch_sequential(phone)
    print(seq)

    print("\nParallel Fetch:")
    par = await fetch_parallel(phone)
    print(par)


if __name__ == "__main__":
    asyncio.run(main())