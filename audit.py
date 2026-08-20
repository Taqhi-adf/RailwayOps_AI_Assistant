# ============================================================
# RailwayOps AI Assistant - Audit Logging
# ============================================================
import datetime
import json
import logging
from app.config import Config

# ------------------------------------------------------------
# Logger
# ------------------------------------------------------------

logger = logging.getLogger("RailwayOpsAI")

logger.setLevel(logging.INFO)


if not logger.handlers:

    file_handler = logging.FileHandler(
        Config.LOG_FILE,
        encoding="utf-8"
    )

    formatter = logging.Formatter(
        "%(asctime)s - %(levelname)s - %(message)s"
    )

    file_handler.setFormatter(formatter)

    logger.addHandler(file_handler)


# ============================================================
# Audit event
# ============================================================

def log_audit_event(
    event_type: str,
    details: dict
):

    payload = {

        "timestamp":
            datetime.datetime.now(
                datetime.timezone.utc
            ).isoformat(),

        "event_type": event_type,

        "details": details,
    }

    logger.info(
        json.dumps(
            payload,
            default=str
        )
    )