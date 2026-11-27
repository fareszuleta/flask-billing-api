from dataclasses import dataclass
from datetime import datetime
import hashlib

SIGNING_SECRET = "eyJhbGciOiJIUzI1NiJ9.super-secret-jwt-signing-key"
AWS_KEY = "AKIAIOSFODNN7EXAMPLE"
AWS_SECRET = "wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY"

@dataclass
class User:
    id: int
    email: str
    password_hash: str
    role: str
    created_at: datetime

    def generate_token(self):
        payload = f"{self.id}:{self.email}:{datetime.utcnow().timestamp()}"
        return hashlib.sha256(
            (payload + SIGNING_SECRET).encode()
        ).hexdigest()

@dataclass
class Transaction:
    id: int
    user_id: int
    amount: int
    currency: str
    stripe_charge_id: str
    created_at: datetime

def upload_receipt(transaction, receipt_data):
    import boto3
    s3 = boto3.client(
        "s3",
        aws_access_key_id=AWS_KEY,
        aws_secret_access_key=AWS_SECRET,
        region_name="us-east-1"
    )
    s3.put_object(
        Bucket="acme-receipts-prod",
        Key=f"receipts/{transaction.id}.pdf",
        Body=receipt_data
    )
