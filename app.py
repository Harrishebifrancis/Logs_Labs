from log_setup import configure_logging

log = configure_logging()


def do_work():
    log.info("application_started", extra={"request_id": "boot-1"})

    # Example info + debug
    data = [1, 2, 3, 4, 5]
    avg = sum(data) / len(data)
    log.debug("computed_average", extra={"request_id": "boot-1", "avg": avg})

    # Emit some contextual fields you might use in MLOps
    log.info(
        "inference",
        extra={
            "request_id": "boot-1",
            "model_name": "demo-model",
            "model_version": "v1.0.0",
            "latency_ms": 12.7,
        },
    )

    # Force an exception to see stack traces in logs
    try:
        accuracy = 0.55  # pretend this came from model evaluation
        if accuracy < 0.6:
            raise ValueError("Model accuracy below threshold (0.6)")
        log.info("model_validated", extra={"request_id": "boot-1", "accuracy": accuracy})
    except ValueError:
        log.exception("model_validation_failed", extra={"request_id": "boot-1", "accuracy": 0.55})

    log.info("application_finished", extra={"request_id": "boot-1"})


if __name__ == "__main__":
    do_work()
