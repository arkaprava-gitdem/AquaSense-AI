import sys
from pathlib import Path

# Add AquaSense project root to Python import path
PROJECT_ROOT = Path(__file__).resolve().parent.parent

if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))
import streamlit as st
import pandas as pd
import plotly.express as px

from streamlit_autorefresh import st_autorefresh

from backend.simulator import generate_sensor_data
from backend.alert_engine import generate_sensor_alerts
from backend.database import (
    initialize_database,
    save_reading,
    get_readings
)

from backend.data_validator import (
    validate_sensor_data,
    get_system_status
)

from backend.hardware_database import get_hardware_readings

from backend.sensor_monitor import check_sensor_health


# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="AquaSense AI",
    page_icon="🐟",
    layout="wide"
)


# ==========================================
# 2. DASHBOARD HEADER
# ==========================================

st.title("🐟 AquaSense AI")

st.subheader(
    "Intelligent Aquaculture Monitoring Platform"
)

st.caption(
    "Smart Water | Real-time Monitoring | Intelligent Analytics"
)

st.warning(
    "DEMO MODE: Overview and demo pages display "
    "simulated readings, not physical sensor measurements."
)

st.divider()


# ==========================================
# 3. SIDEBAR NAVIGATION
# ==========================================

st.sidebar.title("AquaSense Navigation")

page = st.sidebar.radio(
    "Select Module",
    [
        "Overview",
        "Live Monitoring",
        "Analytics",
        "Sensor Management",
        "Alerts",
        "Hardware Monitoring",
        "Reports"
    ]
)

st.sidebar.divider()

st.sidebar.info(
    "System Status: Development Mode"
)


# ==========================================
# 4. DATABASE AND SENSOR DATA
# ==========================================

# Refresh dashboard every 5 seconds

st_autorefresh(
    interval=5000,
    key="sensor_refresh"
)

# Initialize simulation database

initialize_database()

# Generate simulated sensor readings

simulated_df = generate_sensor_data()

# Get latest simulated reading

latest_reading = simulated_df.iloc[-1]

# Convert latest reading to dictionary

reading_data = latest_reading.to_dict()

# Validate simulated readings

validation_results = validate_sensor_data(
    reading_data
)

# Get overall validation status

system_status = get_system_status(
    validation_results
)

# Save valid simulated reading

if system_status == "ALL READINGS VALID":

    save_reading(latest_reading)

# Retrieve simulated reading history

df = get_readings()


# ==========================================
# 5. OVERVIEW PAGE
# ==========================================

if page == "Overview":

    st.header("System Overview")

    st.write(
        "Monitor available water-quality parameters "
        "and explore their measurement history."
    )

    if df.empty:

        st.warning(
            "No sensor readings available."
        )

    else:

        # Latest database reading

        latest = df.iloc[-1]

        # Measurement cards

        col1, col2, col3 = st.columns(3)

        with col1:

            st.metric(
                label="Water Temperature",
                value=f"{latest['Temperature']} °C"
            )

        with col2:

            st.metric(
                label="Water pH",
                value=f"{latest['pH']}"
            )

        with col3:

            st.metric(
                label="Dissolved Oxygen",
                value=f"{latest['Dissolved Oxygen']} mg/L"
            )

        st.divider()

        # SENSOR HEALTH STATUS

        st.subheader("Sensor Health Status")

        col1, col2, col3 = st.columns(3)

        sensors = [
            ("Temperature", col1),
            ("pH", col2),
            ("Dissolved Oxygen", col3)
        ]

        for sensor_name, column in sensors:

            status = validation_results[
                sensor_name
            ]["status"]

            with column:

                if status == "VALID":

                    st.success(
                        f"{sensor_name}: VALID"
                    )

                else:

                    st.error(
                        f"{sensor_name}: INVALID"
                    )

        st.info(
            f"System Validation: {system_status}"
        )

        st.divider()

        # WATER QUALITY GRAPHS

        st.subheader("Water Quality Trends")

        # Temperature graph

        fig1 = px.line(
            df,
            x="Time",
            y="Temperature",
            markers=True,
            title="Water Temperature History"
        )

        st.plotly_chart(
            fig1,
            use_container_width=True
        )

        # pH graph

        fig2 = px.line(
            df,
            x="Time",
            y="pH",
            markers=True,
            title="pH History"
        )

        st.plotly_chart(
            fig2,
            use_container_width=True
        )

        # Dissolved oxygen graph

        fig3 = px.line(
            df,
            x="Time",
            y="Dissolved Oxygen",
            markers=True,
            title="Dissolved Oxygen History"
        )

        st.plotly_chart(
            fig3,
            use_container_width=True
        )


# ==========================================
# 6. LIVE MONITORING PAGE
# ==========================================

elif page == "Live Monitoring":

    st.header("Live Sensor Monitoring")

    st.info(
        "Currently displaying simulated sensor data."
    )

    st.dataframe(
        df,
        use_container_width=True
    )


# ==========================================
# 7. ANALYTICS PAGE
# ==========================================

elif page == "Analytics":

    st.header("Water Quality Analytics")

    if df.empty:

        st.warning(
            "No readings available for analysis."
        )

    else:

        st.write(
            "Summary of the demonstration dataset."
        )

        st.write(
            "Average Temperature:",
            round(df["Temperature"].mean(), 2),
            "°C"
        )

        st.write(
            "Average pH:",
            round(df["pH"].mean(), 2)
        )

        st.write(
            "Average Dissolved Oxygen:",
            round(
                df["Dissolved Oxygen"].mean(), 2
            ),
            "mg/L"
        )


# ==========================================
# 8. SENSOR MANAGEMENT PAGE
# ==========================================

elif page == "Sensor Management":

    st.header("Sensor Management")

    sensor_info = pd.DataFrame({

        "Sensor": [
            "Temperature",
            "pH",
            "Dissolved Oxygen",
            "Turbidity",
            "Ammonia"
        ],

        "Status": [
            "Demo",
            "Demo",
            "Demo",
            "Not Connected",
            "Not Connected"
        ]

    })

    st.dataframe(
        sensor_info,
        use_container_width=True
    )


# ==========================================
# 9. ALERTS PAGE
# ==========================================


elif page == "Alerts":

    st.header("AquaSense AI - Alert Center")

    st.caption(
        "Automatic sensor communication and health alerts"
    )

    # Retrieve hardware readings

    readings = get_hardware_readings()

    hardware_records = [
        reading for reading in readings
        if reading["data_source"] == "HARDWARE"
    ]

    # Analyze sensor health

    sensor_health = check_sensor_health(
        hardware_records,
        timeout_seconds=60
    )

    # Generate alerts

    alerts = generate_sensor_alerts(
        sensor_health
    )

    # Alert summary

    critical_count = sum(
        1 for alert in alerts
        if alert["severity"] == "CRITICAL"
    )

    warning_count = sum(
        1 for alert in alerts
        if alert["severity"] == "WARNING"
    )

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Total Alerts",
        len(alerts)
    )

    col2.metric(
        "Warnings",
        warning_count
    )

    col3.metric(
        "Critical Alerts",
        critical_count
    )

    st.divider()

    # Display alerts

    st.subheader("Active Alerts")

    if not alerts:

        st.success(
            "No sensor communication alerts detected."
        )

    else:

        for alert in alerts:

            st.warning(
                f"""
                **{alert['severity']}**

                Sensor: {alert['sensor']}

                Message: {alert['message']}

                Time: {alert['timestamp']}
                """
            )

    st.divider()

    # Sensor health details

    st.subheader("Sensor Health Details")

    health_rows = []

    for sensor, details in sensor_health.items():

        health_rows.append({

            "Sensor": sensor,
            "Status": details["status"],
            "Last Seen": details["last_seen"]

        })

    health_df = pd.DataFrame(health_rows)

    st.dataframe(
        health_df,
        use_container_width=True,
        hide_index=True
    )



# ==========================================
# 10. HARDWARE MONITORING PAGE
# ==========================================

elif page == "Hardware Monitoring":

    st.title("Hardware Monitoring")

    st.caption(
        "Live readings received from physical sensors"
    )

    # Retrieve hardware database records

    readings = get_hardware_readings()

    # Show only actual hardware records

    hardware_records = [
        reading for reading in readings
        if reading["data_source"] == "HARDWARE"
    ]

    # ======================================
    # SENSOR HEALTH OVERVIEW
    # ======================================

    st.subheader("Sensor Health Overview")

    sensor_health = check_sensor_health(
        hardware_records,
        timeout_seconds=60
    )

    recent_count = sum(
        1 for sensor in sensor_health.values()
        if sensor["status"] == "RECENT"
    )

    stale_count = sum(
        1 for sensor in sensor_health.values()
        if sensor["status"] == "STALE"
    )

    not_seen_count = sum(
        1 for sensor in sensor_health.values()
        if sensor["status"] == "NOT SEEN"
    )

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Recently Reporting",
        recent_count
    )

    col2.metric(
        "Stale Sensors",
        stale_count
    )

    col3.metric(
        "Not Seen",
        not_seen_count
    )

    # ======================================
    # INDIVIDUAL SENSOR STATUS
    # ======================================

    st.subheader("Individual Sensor Status")

    health_rows = []

    for sensor, details in sensor_health.items():

        health_rows.append({

            "Sensor": sensor,

            "Status": details["status"],

            "Last Seen": details["last_seen"]

        })

    health_df = pd.DataFrame(health_rows)

    st.dataframe(
        health_df,
        use_container_width=True,
        hide_index=True
    )

    st.divider()

    # ======================================
    # HARDWARE READING HISTORY
    # ======================================

    st.subheader("Hardware Reading History")

    if not hardware_records:

        st.info(
            "No hardware readings yet. "
            "Connect and configure your ESP32 to begin."
        )

    else:

        # Arrange records in chronological order

        hardware_records.reverse()

        rows = []

        for reading in hardware_records:

            row = {

                "Timestamp": reading["timestamp"],

                "Device ID": reading["device_id"]

            }

            row.update(
                reading["measurements"]
            )

            rows.append(row)

        hardware_df = pd.DataFrame(rows)

        st.success(
            "Hardware data received!"
        )

        st.metric(
            "Total Hardware Readings",
            len(hardware_df)
        )

        # Latest reading

        st.subheader("Latest Sensor Reading")

        st.dataframe(
            hardware_df.tail(1),
            use_container_width=True
        )

        # Complete history

        st.subheader("Complete Reading History")

        st.dataframe(
            hardware_df,
            use_container_width=True
        )

        # ==================================
        # SENSOR TREND GRAPHS
        # ==================================

        st.subheader("Sensor Trends")

        numeric_columns = hardware_df.select_dtypes(
            include="number"
        ).columns.tolist()

        for column in numeric_columns:

            st.write(
                f"### {column}"
            )

            chart_data = hardware_df.set_index(
                "Timestamp"
            )[[column]]

            st.line_chart(
                chart_data
            )


# ==========================================
# 11. REPORTS PAGE
# ==========================================

elif page == "Reports":

    st.header("Sensor Reports")

    st.write(
        "Demonstration measurement history"
    )

    st.dataframe(
        df,
        use_container_width=True
    )

    csv = df.to_csv(
        index=False
    ).encode("utf-8")

    st.download_button(
        label="Download Demo Data as CSV",
        data=csv,
        file_name="aquasense_demo_data.csv",
        mime="text/csv"
    )


# ==========================================
# 12. FOOTER
# ==========================================

st.divider()

st.caption(
    "AquaSense AI | Development Prototype | IEDC Project"
)
