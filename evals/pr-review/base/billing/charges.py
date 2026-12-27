"""Charge a customer through the payment service."""
from httpkit import Client


def charge(customer, cents, transport):
    client = Client("billing", transport)
    return client.send("POST", "/charges", {"customer": customer, "cents": cents})
