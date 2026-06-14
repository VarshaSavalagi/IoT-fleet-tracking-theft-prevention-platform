# Deployment Guide

## Create Virtual Environment

Windows

```bash
python -m venv venv
```

Activate

```bash
venv\Scripts\activate
```

Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Initialize Database

```bash
python main.py
```

---

## Start Subscriber

```bash
python -m src.mqtt.subscriber
```

---

## Start Publisher

```bash
python -m src.mqtt.publisher
```

---

## Launch Dashboard

```bash
streamlit run dashboard/streamlit_dashboard.py
```

---

## Expected Services

Terminal 1:
Subscriber

Terminal 2:
Publisher

Terminal 3:
Dashboard

---

## Technologies

- Python
- MQTT
- SQLite
- Streamlit
- Folium
- Pandas