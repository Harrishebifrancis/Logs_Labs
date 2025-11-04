# MLOps Structured Logging Example

This project demonstrates a **structured logging setup** in Python designed for **machine learning operations (MLOps)** or other production-grade systems. It produces both **human-readable console output** and **JSON-formatted log files**, making it easy to analyze, parse, and integrate logs with external monitoring systems (e.g., ELK, Datadog, or CloudWatch).

---

## 📁 Project Structure

```
.
├── log_setup.py          # Logging configuration module
├── main.py               # Example script using the logger
└── logs/
    └── app.log           # Rotating JSON log file output
```

---

## ⚙️ Features

- **Structured JSON logging** for easy machine parsing  
- **Console + File logging** with separate formatters  
- **Automatic daily log rotation** (keeps 7 days)  
- **UTC timestamps** for consistency  
- **Extra contextual fields** (e.g., `request_id`, `model_name`, etc.)  
- **Stack trace capture** on exceptions  

---

## 🧩 How It Works

### 1. JSONFormatter
Custom `JSONFormatter` converts Python log records into structured JSON with keys like:

```json
{
  "timestamp": "2025-11-03T10:12:45.120Z",
  "level": "INFO",
  "logger": "MLOps_Logger",
  "message": "application_started",
  "request_id": "boot-1"
}
```

### 2. Handlers
- **Console handler** (optionally JSON-formatted)
- **TimedRotatingFileHandler** for `logs/app.log` (rotates daily)

### 3. Environment Variables

| Variable | Description | Default |
|-----------|--------------|----------|
| `LOG_LEVEL` | Sets log level (`DEBUG`, `INFO`, etc.) | `INFO` |
| `LOG_JSON_CONSOLE` | Set to `"1"` to output JSON to console | `"0"` |

---

## 🚀 Usage

### 1. Configure logging

```python
from log_setup import configure_logging

log = configure_logging()
```

### 2. Use in your code

```python
log.info("application_started", extra={"request_id": "boot-1"})
```

### 3. Run the example

```bash
python main.py
```

This will:
- Print logs to the console
- Save JSON logs to `logs/app.log`
- Demonstrate `info`, `debug`, and `exception` messages

---

## 🧠 Example Log Output

**Console (default)**:
```
2025-11-03 10:13:12 - MLOps_Logger - INFO - application_started
2025-11-03 10:13:12 - MLOps_Logger - DEBUG - computed_average
```

**File (`logs/app.log`)**:
```json
{"timestamp": "2025-11-03T10:13:12.233Z", "level": "ERROR", "message": "model_validation_failed", "exception": "Traceback ..."}
```

---

## 🧰 Extending for MLOps

This logger supports contextual fields like:

- `model_name`
- `model_version`
- `latency_ms`
- `accuracy`
- `request_id`

You can easily integrate this into:

- **Model inference services**
- **Pipeline orchestration logs**
- **Monitoring dashboards**

---