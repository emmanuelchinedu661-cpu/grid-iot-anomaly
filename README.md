# GridDB IoT Anomaly Detection

Anomaly detection on industrial IoT sensor data using GridDB, python , and scikit-learn.

![Dahboard] (anomaly_dashboard_screenshot.png)

---

## Tech Stack
- **GridDB** - Time-series database.
- **Python 3.12**
- **scikit-learn** - Isolation Forest anomaly detection
- **Plotly** - Interactive dashboard
- **Docker** - Running GridDB on Mac
___

## Project Files
| File | Purpose |
|--|---|
| `simulate_data.py` | Generates 2,000 sensor readings |
| `store_data.py` | Stores data in GridDB |
| `query_data.py` | Queries data from GridDB |
| `detect_anomalies.py` | Detects anomalies usibg Isolation Forest |
| `visualize.py` | Builds interactive Plotly dashboard |
| `main.py` | Runs the full pipeline |

___

# Quick start
```bash
docker run -d --name griddb -p 10001:10001 griddbnet/griddb
pip install -r requirements.txt
python main.py
```
---
## Author
**Imo Emmanuel** - Freelance Data Analyst & Developer
[LinkedIn](https://www.linkedin.com/in/emmanuelimo) | [GitHub](https://github.com/emmanuelchinedu661)