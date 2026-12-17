"""Day 21: Logging (Python Foundations)"""

import logging

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
log = logging.getLogger("demo")
log.info("starting job")
log.warning("slow query: %.2fs", 1.5)
try:
    1 / 0
except ZeroDivisionError:
    log.exception("job failed")
