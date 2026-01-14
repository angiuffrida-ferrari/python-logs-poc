import logging
import logging_loki
import time

# 1. Configure the Loki Handler
handler = logging_loki.LokiHandler(
    url="http://localhost:3100/loki/api/v1/push", 
    tags={"application": "payment-service", "environment": "production"},
    version="1",
)

# 2. Setup standard Python logging
logger = logging.getLogger("my-service")
logger.setLevel(logging.INFO)
logger.addHandler(handler)

# 3. Generate some logs
while True:
    logger.info(
        "Transaction processed successfully", 
        extra={"tags": {"user_id": "123", "status": "success"}}
    )
    time.sleep(5)
    
    logger.error(
        "Connection timeout in database", 
        extra={"tags": {"service": "postgres", "status": "fail"}}
    )
    time.sleep(10)