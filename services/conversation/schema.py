from sqlalchemy import (
    Table, Column, Text, TIMESTAMP, MetaData
)
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.sql import func

metadata = MetaData()

conversation_state = Table(
    "conversation_state",
    metadata,
    Column("conversation_id", Text, primary_key=True),
    Column("state", JSONB, nullable=False),
    Column("updated_at", TIMESTAMP, server_default=func.now()),
)