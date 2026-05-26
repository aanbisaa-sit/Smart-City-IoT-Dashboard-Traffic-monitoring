# Architecture

## Data Flow

```
IoT Sensors -> MQTT -> Ingestion -> TimescaleDB -> API -> Dashboard
                                              -> Alert Manager -> Email/Slack
```
