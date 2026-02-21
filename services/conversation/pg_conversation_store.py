
from sqlalchemy import select, func
from sqlalchemy.dialects.postgresql import insert
from services.common.db import engine
import logging
from services.conversation.schema import conversation_state
from services.conversation.conversation_state import ConversationState
import logging

logger = logging.getLogger(__name__)




logger = logging.getLogger(__name__)


class PGConversationStore:

    def load(self, cid: str):
        stmt = (
            select(conversation_state.c.state)
            .where(conversation_state.c.conversation_id == cid)
        )

        with engine.connect() as conn:
            row = conn.execute(stmt).fetchone()

        if not row:
            return ConversationState()

        return ConversationState(**row.state)


    def save(self, cid: str, state: ConversationState):

        stmt = insert(conversation_state).values(
            conversation_id=cid,
            state=state.__dict__,
        )

        stmt = stmt.on_conflict_do_update(
            index_elements=["conversation_id"],
            set_={
                "state": stmt.excluded.state,
                "updated_at": func.now(),
            },
        )

        try:
            with engine.begin() as conn:  # auto commit
                conn.execute(stmt)

        except Exception:
            logger.exception("conversation_state upsert failed")



# class PGConversationStore:

#     def __init__(self):
#         self.conn = psycopg2.connect(
#             host="postgres",
#             dbname="ragdb",
#             user="escte",
#             password="escte"
#         )

#     def load(self, cid: str) -> ConversationState:
#         try:
#             cur = self.conn.cursor()

#             cur.execute(
#                 "SELECT state FROM conversation_state WHERE conversation_id=%s",
#                 (cid,)
#             )

#             row = cur.fetchone()

#             print(row)

#             if not row:
#                 return ConversationState()

#             return ConversationState(**row[0])
#         except Exception as err:
#             logger.error(f"conversation_state load error: {err} ")


#     def save(self, cid: str, state: ConversationState):
#         try:
#             cur = self.conn.cursor()

#             cur.execute("""
#             INSERT INTO conversation_state (conversation_id, state)
#             VALUES (%s, %s)
#             ON CONFLICT (conversation_id)
#             DO UPDATE SET
#                 state = EXCLUDED.state,
#                 updated_at = NOW()
#             """, (cid, json.dumps(state.__dict__)))

#             self.conn.commit()
#         except Exception as err:
#             logger.error(f"conversation_state save error: {err}")


