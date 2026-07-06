import streamlit as st
import pandas as pd
import plotly.express as px
import numpy as np
from datetime import timedelta
from PIL import Image
import os
import warnings
warnings.filterwarnings('ignore')

# ============================================
# 1. Page Setup
# ============================================
st.set_page_config(page_title="DRY2LIFE - Bio-Digital Intelligence", layout="wide")

# ============================================
# 2. Custom CSS
# (Colors are pinned explicitly everywhere so the app looks identical
#  whether the user's browser/OS is in Light or Dark mode. Streamlit
#  otherwise inherits the OS theme and can turn text invisible.)
# ============================================
st.markdown("""
<style>
    /* General font size & text color fallback (main content area only) */
    .main, .main p, .main span, .main label, .main li {
        font-size: 18px;
        color: #1A237E !important;
    }

    /* Metric cards styling */
    .stMetric {
        background-color: #E3F2FD !important;
        padding: 15px !important;
        border-radius: 15px !important;
        border: 1px solid #2196F3 !important;
        box-shadow: 0 4px 12px rgba(33, 150, 243, 0.2) !important;
    }

    /* Metric card text color */
    .stMetric label {
        color: #0D47A1 !important;
        font-size: 14px !important;
        font-weight: bold !important;
    }

    .stMetric div {
        color: #0D47A1 !important;
        font-size: 28px !important;
        font-weight: bold !important;
    }

    /* Page background - forced bright/clean gradient regardless of OS theme */
    .stApp {
        background: linear-gradient(135deg, #F5F7FA 0%, #E8ECF1 100%) !important;
    }

    /* Info box styling */
    div[data-testid="stInfo"] {
        background-color: #E8F5E9 !important;
        border-left: 5px solid #4CAF50 !important;
        border-radius: 10px !important;
    }
    div[data-testid="stInfo"] p, div[data-testid="stInfo"] span {
        color: #1B5E20 !important;
    }

    /* Expander styling */
    div[data-testid="stExpander"] {
        background-color: #f0f2f6 !important;
        border-radius: 10px;
        padding: 10px;
    }
    div[data-testid="stExpander"] p, div[data-testid="stExpander"] span,
    div[data-testid="stExpander"] label {
        color: #1A237E !important;
    }

    /* Headers - forced colors so they never turn invisible in Dark Mode */
    h1 {
        color: #0D47A1 !important;
        font-weight: bold !important;
    }
    h2 {
        color: #1565C0 !important;
        font-weight: bold !important;
    }
    h3, h4 {
        color: #1E88E5 !important;
        font-weight: bold !important;
    }

    /* Caption fix - Streamlit renders captions inside stCaptionContainer / <small> */
    [data-testid="stCaptionContainer"],
    [data-testid="stCaptionContainer"] p,
    [data-testid="stCaptionContainer"] span,
    .main small,
    .main small p {
        color: #3949AB !important;
        opacity: 1 !important;
        font-size: 14px !important;
    }

    /* Expander header fix - the clickable <summary> row keeps a dark theme
       background/text otherwise, making the title unreadable */
    div[data-testid="stExpander"] summary {
        background-color: #f0f2f6 !important;
        border-radius: 10px !important;
    }
    div[data-testid="stExpander"] summary p,
    div[data-testid="stExpander"] summary span {
        color: #1A237E !important;
        font-weight: bold !important;
    }
    div[data-testid="stExpander"] summary svg {
        fill: #1A237E !important;
    }

    /* Warning box */
    div[data-testid="stWarning"] {
        background-color: #fff3e0 !important;
        border-left: 5px solid #ffaa00 !important;
    }
    div[data-testid="stWarning"] p {
        color: #E65100 !important;
    }

    /* Error box */
    div[data-testid="stError"] {
        background-color: #ffe8e8 !important;
        border-left: 5px solid #ff0000 !important;
    }
    div[data-testid="stError"] p {
        color: #B71C1C !important;
    }

    /* Success box */
    div[data-testid="stSuccess"] {
        background-color: #e0ffe0 !important;
        border-left: 5px solid #00aa00 !important;
    }
    div[data-testid="stSuccess"] p {
        color: #1B5E20 !important;
    }

    /* ---------- Sidebar: pinned background + pinned text color ---------- */
    /* Fixes the same Dark-Mode invisibility bug, but inside the sidebar,
       where labels (sliders, selectboxes) live on their own background. */
    [data-testid="stSidebar"] {
        background-color: #F0F2F6 !important;
    }
    [data-testid="stSidebar"] label,
    [data-testid="stSidebar"] p,
    [data-testid="stSidebar"] span,
    [data-testid="stSidebar"] .stSlider label,
    [data-testid="stSidebar"] .stSelectbox label {
        color: #0D47A1 !important;
        font-size: 16px;
        font-weight: bold;
    }
    [data-testid="stSidebar"] h1,
    [data-testid="stSidebar"] h2,
    [data-testid="stSidebar"] h3 {
        color: #0D47A1 !important;
    }
</style>
""", unsafe_allow_html=True)

# ============================================
# 3. Title & Header
# ============================================
st.title("🌾 DRY2LIFE - Bio-Digital Intelligence Platform")
st.markdown("### *From Saline to Sustainable: Empowering Soils through Bio-Digital Tech*")
st.caption("Adaptive Farming Intelligence | Bio-Digital Platform for Salinity Management")

# ============================================
# 4. IoT Simulation Video
# ============================================
st.markdown("---")
st.markdown("## 🎥 IoT Device Simulation - Real-time Monitoring")

with st.expander("📡 Click to watch IoT sensors simulation", expanded=True):
    # إنشاء 3 أعمدة: العمود الأوسط هو اللي هنحط فيه الفيديو لتصغير حجمه ووضعه في المنتصف
    v_col1, v_col2, v_col3 = st.columns([1, 2, 1])
    with v_col2:
        try:
            st.video("iot_simulation.mp4")
            st.caption("Simulation of sensor readings (Temperature - Humidity - Salinity) sent from the field")
        except Exception:
            st.warning("⚠️ Video file 'iot_simulation.mp4' not found.")

# ============================================
# 5. Load Egyptian Research Data
# ============================================
@st.cache_data
def load_data():
    try:
        df = pd.read_csv("dry2life_research_data.csv", on_bad_lines='skip')
        return df
    except FileNotFoundError:
        st.warning("⚠️ Data file not found, using simulated data")
        data = {
            'salinity_dsm': [0, 2, 4, 6, 8, 10, 12, 0, 2, 4, 6, 8, 10, 12],
            'root_length_cm': [17, 15.5, 14, 12, 10, 8, 6, 17, 16.5, 15.8, 14.5, 13, 11, 9.5],
            'treatment': ['Control'] * 7 + ['PGPR Treated'] * 7,
            'grain_yield_tha': [4.8, 4.5, 4.0, 3.2, 2.5, 1.8, 1.2, 4.8, 4.7, 4.5, 4.2, 3.9, 3.5, 3.0]
        }
        return pd.DataFrame(data)


df = load_data()


# ============================================
# 5b. Load Field Sensor Time Series (shared by Section 12 and 14)
# ============================================
@st.cache_data
def load_simulated_series():
    """Read simulated_data.csv once and reuse it everywhere it's needed,
    instead of re-reading the file in every section that needs it."""
    df_sim = pd.read_csv("simulated_data.csv")
    df_sim['timestamp'] = pd.to_datetime(df_sim['timestamp'])
    return df_sim.sort_values('timestamp')


# ============================================
# 6. Sidebar Inputs
# ============================================
with st.sidebar:
    st.header("📊 Soil & Crop Inputs")
    st.markdown("---")

    salinity = st.slider("🧂 Salinity (dS/m)", 0.0, 20.0, 7.8, 0.1)
    moisture = st.slider("💧 Soil Moisture (%)", 0, 100, 53)
    temperature = st.slider("🌡️ Temperature (°C)", 15, 45, 23)
    humidity = st.slider("💨 Air Humidity (%)", 20, 90, 60)

    soil_type = st.selectbox("🏞️ Soil Type", ["Sandy", "Loamy", "Clayey", "Silty"])

    growth_stage = st.selectbox("🌱 Growth Stage", [
        "Establishment",
        "Tillering",
        "Stem Elongation",
        "Flowering",
        "Maturity"
    ])

    st.markdown("---")
    st.caption("📚 Based on Egyptian Research: Zaki 2025, El-Akhdar 2025")

# ============================================
# 7. Zone Determination & Recommendations
# ============================================
if salinity < 4:
    zone = "🟢 Zone A - Low Salinity"
    zone_color = "success"
    recommendation = "Standard smart irrigation"
    bio_dosing = "No PGPR needed"
    bio_frequency = "Not required"
elif 4 <= salinity < 8:
    zone = "🟡 Zone B - Moderate Salinity"
    zone_color = "warning"
    recommendation = "Apply PGPR bio-remediation"
    bio_dosing = "Mixture: Stutzerimonas stutzeri"
    bio_frequency = "Every 2 weeks"
else:
    zone = "🔴 Zone C - High Salinity"
    zone_color = "error"
    recommendation = "Intensive treatment + Micro-flushing"
    bio_dosing = "High dose PGPR + additives"
    bio_frequency = "Weekly"

# ============================================
# 8. Yield Estimation
# ============================================
def estimate_yield(salinity, has_pgpr=True):
    base_yield = 11.5
    if has_pgpr:
        reduction = max(0, (salinity - 3.5) * 0.05)
    else:
        reduction = max(0, (salinity - 3.5) * 0.15)
    estimated = base_yield * (1 - min(reduction, 0.8))
    return max(0.5, round(estimated, 1))


yield_with_pgpr = estimate_yield(salinity, True)
yield_without_pgpr = estimate_yield(salinity, False)
yield_improvement = round(((yield_with_pgpr - yield_without_pgpr) / yield_without_pgpr) * 100, 1)

# ============================================
# 9. Water Requirements
# ============================================
water_requirements = {
    "Establishment": 500,
    "Tillering": 600,
    "Stem Elongation": 550,
    "Flowering": 500,
    "Maturity": 350
}
total_water_mm = water_requirements.get(growth_stage, 500)
irrigations_count = round(total_water_mm / 120) + 1

# ============================================
# 10. Main Dashboard (Current Status + Charts)
# ============================================
st.markdown("---")
col1, col2 = st.columns([1, 1.5])

# ---------- Left column ----------
with col1:
    st.markdown("### 📊 Current Status")

    m1, m2, m3 = st.columns(3)
    with m1:
        st.metric("🧂 Salinity", f"{salinity} dS/m")
    with m2:
        st.metric("💧 Moisture", f"{moisture}%")
    with m3:
        st.metric("🌡️ Temperature", f"{temperature}°C")

    st.markdown(f"""
    <div style="background-color: #f0f2f6; padding: 15px; border-radius: 10px; margin: 10px 0;">
        <b>🏞️ Soil Type:</b> {soil_type}<br>
        <b>🌱 Growth Stage:</b> {growth_stage}
    </div>
    """, unsafe_allow_html=True)

    if zone_color == "success":
        st.success(f"**Classification:** {zone}")
    elif zone_color == "warning":
        st.warning(f"**Classification:** {zone}")
    else:
        st.error(f"**Classification:** {zone}")

    st.markdown("### 💊 Bio-Remediation Recommendation")
    st.info(f"""
    - **Bio-agent:** {bio_dosing}
    - **Frequency:** {bio_frequency}
    - **Action:** {recommendation}
    """)

    st.markdown("### 💧 Irrigation Recommendations")

    if moisture < 40 and growth_stage in ["Tillering", "Flowering"]:
        irrigation_priority = "🔴 **Urgent!** - Critical stage"
    elif moisture < 50:
        irrigation_priority = "🟡 Priority - Irrigate soon"
    else:
        irrigation_priority = "🟢 Good - Continue current schedule"

    st.markdown(f"""
    - **Seasonal Water Need:** {total_water_mm} mm
    - **Recommended Irrigations:** {irrigations_count}
    - **Micro-flush:** Every 30 days
    - **Irrigation Status:** {irrigation_priority}
    """)

# ---------- Right column ----------
with col2:
    st.markdown("### 📈 PGPR Effect on Root Growth")

    fig_root = px.line(
        df, x="salinity_dsm", y="root_length_cm", color="treatment",
        title="Salinity Effect on Root Length",
        labels={"salinity_dsm": "Salinity (dS/m)",
                "root_length_cm": "Root Length (cm)",
                "treatment": "Treatment"}
    )
    fig_root.update_layout(height=400, title_font_size=16)
    st.plotly_chart(fig_root, use_container_width=True)

    st.markdown("### 🌾 PGPR Effect on Grain Yield")

    yc1, yc2, yc3 = st.columns(3)
    with yc1:
        st.metric("Without PGPR", f"{yield_without_pgpr} ton/ha")
    with yc2:
        st.metric("With PGPR", f"{yield_with_pgpr} ton/ha", delta=f"+{yield_improvement}%")
    with yc3:
        st.metric("Difference", f"{yield_with_pgpr - yield_without_pgpr:.1f} ton/ha")

    salinity_range = np.arange(0, 16, 1)
    yields_with = [estimate_yield(s, True) for s in salinity_range]
    yields_without = [estimate_yield(s, False) for s in salinity_range]

    fig_yield = px.line(title="Wheat Yield Estimation Under Salinity Stress")
    fig_yield.add_scatter(x=salinity_range, y=yields_without, name="Without PGPR", mode="lines")
    fig_yield.add_scatter(x=salinity_range, y=yields_with, name="With PGPR", mode="lines")
    fig_yield.update_layout(height=400, title_font_size=16,
                             xaxis_title="Salinity (dS/m)",
                             yaxis_title="Yield (ton/ha)")
    st.plotly_chart(fig_yield, use_container_width=True)

# ============================================
# ========== PHASE 2 - ADDED FEATURES ==========
# ============================================
st.markdown("---")
st.markdown("## 🚀 Phase 2: Smart Decision Engine")

# ============================================
# 11. Smart Alerts
# ============================================
st.markdown("### ⚠️ Alerts & Recommendations")

alert_count = 0

# Salinity alert
if salinity > 8:
    st.error("🔴 **URGENT!** Salinity too high (>8 dS/m) - Soil flushing recommended immediately!")
    alert_count += 1
elif salinity > 6:
    st.warning("🟡 **Alert:** Salinity increasing - Apply PGPR this week")
    alert_count += 1
else:
    st.success("✅ Salinity at safe level")

# Moisture alert
if moisture < 30:
    st.error("🔴 **URGENT!** Moisture critically low - Immediate irrigation required!")
    alert_count += 1
elif moisture < 45 and growth_stage in ["Tillering", "Flowering"]:
    st.warning("🟡 **Alert:** Low moisture at critical stage - Irrigate within 48 hours")
    alert_count += 1
else:
    st.success("✅ Moisture level adequate")

# Temperature alert
if temperature > 38:
    st.error("🔴 **Alert!** Extreme temperature - High plant stress")
    alert_count += 1
elif temperature > 35:
    st.warning("🟡 **Alert:** High temperature - Increased evaporation and salinity risk")
    alert_count += 1
else:
    st.success("✅ Temperature optimal")

if alert_count == 0:
    st.info("ℹ️ All indicators within normal range")

st.markdown("---")

# ============================================
# 12. Time Series Data (Weekly)
# ============================================
st.markdown("### 📅 Soil Condition - Last 7 Days")

try:
    df_sim = load_simulated_series()

    last_date = df_sim['timestamp'].max()
    week_ago = last_date - pd.Timedelta(days=7)
    df_week = df_sim[df_sim['timestamp'] >= week_ago]

    col_t1, col_t2 = st.columns(2)

    with col_t1:
        fig_sim_salinity = px.line(
            df_week, x='timestamp', y='salinity_EC_dSm',
            title="📈 Salinity Trend (Last 7 Days)",
            labels={"timestamp": "Date/Time", "salinity_EC_dSm": "Salinity (dS/m)"}
        )
        fig_sim_salinity.update_layout(height=350)
        st.plotly_chart(fig_sim_salinity, use_container_width=True)

    with col_t2:
        fig_sim_humidity = px.line(
            df_week, x='timestamp', y='humidity_%',
            title="💧 Soil Moisture Trend (Last 7 Days)",
            labels={"timestamp": "Date/Time", "humidity_%": "Moisture (%)"}
        )
        fig_sim_humidity.update_layout(height=350)
        st.plotly_chart(fig_sim_humidity, use_container_width=True)

    st.markdown("#### 🤖 System Decisions (Last 7 Days)")
    decisions_count = df_week['system_decision'].value_counts().reset_index()
    decisions_count.columns = ['Decision', 'Count']
    st.dataframe(decisions_count, use_container_width=True, hide_index=True)

    with st.expander("📋 Last 10 Field Readings"):
        st.dataframe(df_sim.tail(10), use_container_width=True)

except FileNotFoundError:
    # Fallback simulated data if the file is missing
    days = ['Sun', 'Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat']

    rng = np.random.default_rng(seed=42)  # fixed seed -> stable fallback numbers
    weekly_salinity = [max(0, round(salinity + rng.uniform(-0.5, 0.5), 1)) for _ in range(7)]
    weekly_moisture = [max(20, min(80, round(moisture + rng.uniform(-5, 5)))) for _ in range(7)]

    col_t1, col_t2 = st.columns(2)

    with col_t1:
        fig_fallback = px.line(
            x=days, y=weekly_salinity,
            title="Salinity Trend (Simulated - File Not Found)",
            labels={"x": "Day", "y": "Salinity (dS/m)"}
        )
        fig_fallback.add_scatter(x=days, y=weekly_salinity, mode='lines+markers')
        fig_fallback.update_layout(height=350)
        st.plotly_chart(fig_fallback, use_container_width=True)

    with col_t2:
        fig_fallback2 = px.line(
            x=days, y=weekly_moisture,
            title="Moisture Trend (Simulated - File Not Found)",
            labels={"x": "Day", "y": "Moisture (%)"}
        )
        fig_fallback2.add_scatter(x=days, y=weekly_moisture, mode='lines+markers')
        fig_fallback2.update_layout(height=350)
        st.plotly_chart(fig_fallback2, use_container_width=True)

st.markdown("---")

# ============================================
# 13. Advanced Analysis & Precise Recommendations
# ============================================
with st.expander("📊 Advanced Analysis - Precision Recommendations"):
    base_need = water_requirements.get(growth_stage, 500) / 4

    if temperature > 35:
        temp_factor = 1.3
    elif temperature > 30:
        temp_factor = 1.15
    else:
        temp_factor = 1.0

    humidity_factor = 1 - (humidity / 200)
    weekly_need = round(base_need * temp_factor * humidity_factor)
    weekly_need = max(50, min(150, weekly_need))

    col_x, col_y = st.columns(2)

    with col_x:
        st.markdown("#### 💧 Advanced Irrigation Recommendations")
        st.markdown(f"""
        - **Weekly Water Requirement:** {weekly_need} mm
        - **Weekly Irrigations:** {max(1, round(weekly_need / 40))}
        - **Best Time to Irrigate:** {"🌅 Early Morning" if temperature < 30 else "🌙 Evening"}
        - **Irrigation Type:** {"Drip Irrigation" if soil_type in ["Sandy", "Loamy"] else "Surface Irrigation"}
        """)

    with col_y:
        st.markdown("#### 🧬 Advanced PGPR Recommendations")

        if salinity < 4:
            pgpr_dose = "Not required"
            pgpr_freq = "-"
        elif salinity < 8:
            pgpr_dose = "2 L/feddan"
            pgpr_freq = "Every 2 weeks"
        else:
            pgpr_dose = "4 L/feddan"
            pgpr_freq = "Weekly"

        st.markdown(f"""
        - **Recommended Dose:** {pgpr_dose}
        - **Frequency:** {pgpr_freq}
        - **Bio-agent:** Stutzerimonas stutzeri
        - **Treatment Duration:** Until salinity drops below 6 dS/m
        """)

    st.markdown("#### 📈 Expected Improvement After 30 Days Treatment")

    if salinity < 8:
        expected_improvement = "30-40%"
        improvement_color = "🟢"
        progress_val = 0.35
    else:
        expected_improvement = "50-60%"
        improvement_color = "🟡"
        progress_val = 0.55

    st.markdown(f"{improvement_color} **Expected Grain Yield Improvement:** {expected_improvement}")
    st.progress(progress_val)

# ============================================
# 14. LSTM Multi-Step Forecast (AI Prediction)
# ============================================
st.markdown("---")
st.markdown("## 🤖 LSTM Multi-Step Forecast (Next 7 Days)")

LOOKBACK = 7
FORECAST_DAYS = 7
SEED = 42


def make_fallback_forecast(df_sim_data: pd.DataFrame):
    """Linear-trend fallback used when LSTM can't run (import error,
    not enough data, or any other failure)."""
    df_sim_data = df_sim_data.sort_values('timestamp')
    last_vals = df_sim_data['salinity_EC_dSm'].tail(14).values
    last_date = df_sim_data['timestamp'].max()

    if len(last_vals) < 2:
        last_val = last_vals[-1] if len(last_vals) else 0
        predictions = np.full(FORECAST_DAYS, last_val)
    else:
        x_vals = np.arange(len(last_vals))
        coeffs = np.polyfit(x_vals, last_vals, 1)
        poly = np.poly1d(coeffs)
        predictions = poly(np.arange(len(last_vals), len(last_vals) + FORECAST_DAYS))

    predictions = np.clip(predictions, 0, None)
    future_dates = [last_date + timedelta(days=i + 1) for i in range(FORECAST_DAYS)]
    return np.array(future_dates), predictions, "Linear Trend (Fallback)"


@st.cache_resource(show_spinner=False)
def train_lstm_cached(scaled_data_bytes: bytes, n_rows: int, lookback: int):
    """Train the LSTM once and cache it. scaled_data_bytes/n_rows are part of
    the cache key so a new model is trained only when the underlying data changes."""
    import tensorflow as tf
    from tensorflow.keras.models import Sequential
    from tensorflow.keras.layers import LSTM, Dense

    tf.random.set_seed(SEED)
    np.random.seed(SEED)

    scaled_data = np.frombuffer(scaled_data_bytes, dtype='float32').reshape(n_rows, 1)

    X, y = [], []
    for i in range(lookback, len(scaled_data)):
        X.append(scaled_data[i - lookback:i, 0])
        y.append(scaled_data[i, 0])
    X, y = np.array(X), np.array(y)
    X = X.reshape((X.shape[0], X.shape[1], 1))

    model = Sequential()
    model.add(LSTM(50, activation='relu', input_shape=(lookback, 1)))
    model.add(Dense(1))
    model.compile(optimizer='adam', loss='mse')
    model.fit(X, y, epochs=20, batch_size=8, verbose=0)
    return model


def run_lstm_forecast(df_sim_data: pd.DataFrame):
    from sklearn.preprocessing import MinMaxScaler

    df_sim_data = df_sim_data.sort_values('timestamp')
    data = df_sim_data[['salinity_EC_dSm']].values.astype('float32')

    if len(data) <= LOOKBACK:
        raise ValueError(f"Not enough data for LSTM (need > {LOOKBACK} rows, got {len(data)}).")

    scaler = MinMaxScaler(feature_range=(0, 1))
    scaled_data = scaler.fit_transform(data)

    model = train_lstm_cached(
        scaled_data.astype('float32').tobytes(),
        len(scaled_data),
        LOOKBACK,
    )

    last_sequence = scaled_data[-LOOKBACK:].reshape(1, LOOKBACK, 1)
    predictions_scaled = []
    for _ in range(FORECAST_DAYS):
        pred = model.predict(last_sequence, verbose=0)
        predictions_scaled.append(pred[0, 0])
        new_input = np.append(last_sequence[0, 1:, 0], pred[0, 0]).reshape(1, LOOKBACK, 1)
        last_sequence = new_input

    predictions = scaler.inverse_transform(np.array(predictions_scaled).reshape(-1, 1)).flatten()
    predictions = np.clip(predictions, 0, None)

    last_date = df_sim_data['timestamp'].max()
    future_dates = np.array([last_date + timedelta(days=i + 1) for i in range(FORECAST_DAYS)])

    return future_dates, predictions, "LSTM"


try:
    df_sim_forecast = load_simulated_series()

    method_used = None
    try:
        future_dates, predictions, method_used = run_lstm_forecast(df_sim_forecast)
    except ImportError:
        st.warning("⚠️ TensorFlow not installed. Using Linear Regression for forecasting (install TensorFlow for LSTM).")
        future_dates, predictions, method_used = make_fallback_forecast(df_sim_forecast)
    except Exception as e:
        st.warning(f"⚠️ LSTM forecasting failed ({str(e)}). Falling back to linear trend.")
        future_dates, predictions, method_used = make_fallback_forecast(df_sim_forecast)

    df_future = pd.DataFrame({
        'Date': future_dates,
        'Predicted Salinity (dS/m)': predictions
    })

    fig_lstm = px.line(
        df_future, x='Date', y='Predicted Salinity (dS/m)',
        title=f'Predicted Soil Salinity (Next 7 Days) - {method_used}',
        labels={'Date': 'Date', 'Predicted Salinity (dS/m)': 'Salinity (dS/m)'}
    )
    fig_lstm.add_scatter(x=df_future['Date'], y=df_future['Predicted Salinity (dS/m)'],
                          mode='lines+markers', name='Predicted')
    fig_lstm.update_layout(height=400)
    st.plotly_chart(fig_lstm, use_container_width=True)

    st.markdown("#### 🤖 System Decisions (Next 7 Days Forecast)")

    decisions_list = []
    for val in predictions:
        if val > 8:
            decisions_list.append("PGPR + IRR ON")
        elif val > 6:
            decisions_list.append("IRRIGATE NOW")
        else:
            decisions_list.append("SYSTEM OK")

    df_decisions = pd.DataFrame({
        'Date': [pd.Timestamp(d).strftime('%b %d') for d in future_dates],
        'Predicted Salinity': [round(v, 2) for v in predictions],
        'Decision': decisions_list
    })
    st.dataframe(df_decisions, use_container_width=True, hide_index=True)

    st.markdown("#### 📊 Decision Counts")
    decision_counts = df_decisions['Decision'].value_counts().reset_index()
    decision_counts.columns = ['Decision', 'Count']
    total = decision_counts['Count'].sum()
    decision_counts['Percentage'] = (decision_counts['Count'] / total * 100).round(1).astype(str) + '%'
    st.dataframe(decision_counts, use_container_width=True, hide_index=True)

except FileNotFoundError:
    st.error("⚠️ simulated_data.csv not found. Please make sure the file exists in the app directory.")
except Exception as e:
    st.error(f"⚠️ Unexpected error in forecasting section: {str(e)}")

# ============================================
# 15. Scientific References
# ============================================
st.markdown("---")
with st.expander("📚 Scientific References - Egyptian Research"):
    st.markdown("""
    | Researcher | Finding |
    |------------|---------|
    | **El-Akhdar et al. (2025)** | 197% grain yield improvement using multi-strain PGPR |
    | **Zaki et al. (2025)** | 70% salinity impact reduction + 115% root length increase |
    | **Fouad et al. (2026)** | 92% chlorophyll retention at 15 dS/m salinity |
    """)

# ============================================
# 16. Remote Sensing & GIS Analysis (West Minya Case Study)
# ============================================
st.markdown("---")
st.markdown("## 🛰️ Remote Sensing & GIS Analysis (West Minya Case Study)")
st.markdown(
    "🔬 **Scientific Evidence:** Analyzing the strong correlation between soil salinity layers "
    "and vegetation stress using Sentinel-2 satellite imagery."
)

# Tabs give each map the full width instead of squeezing them into columns
tab_ndvi, tab_salinity = st.tabs([
    "🌱 Vegetation Health Map (NDVI)",
    "🧂 Soil Salinity Map (NDSI)"
])


def find_and_load_image(keyword):
    """
    دالة ذكية تبحث في المجلد الرئيسي ومجلد screenshots عن أي صورة
    يحتوي اسمها على الكلمة المفتاحية (مثل ndvi أو salinity)، بغض النظر
    عن حالة الأحرف، لتفادي مشاكل اختلاف تسمية الملفات المرفوعة.
    """
    keyword_lower = keyword.lower()
    search_dirs = ['.', 'screenshots']

    for folder in search_dirs:
        if os.path.exists(folder):
            # sorted() يضمن نفس النتيجة كل مرة لو فيه أكتر من ملف مطابق
            for file in sorted(os.listdir(folder)):
                if keyword_lower in file.lower() and file.lower().endswith(('.png', '.jpg', '.jpeg')):
                    full_path = os.path.join(folder, file)
                    try:
                        return Image.open(full_path)
                    except Exception:
                        pass
    return None


with tab_ndvi:
    ndvi_img = find_and_load_image('ndvi')
    if ndvi_img is not None:
        # تقسيم المساحة لتصغير الصورة وجعلها في المنتصف
        img_col1, img_col2, img_col3 = st.columns([1, 3, 1])
        with img_col2:
            st.image(
                ndvi_img,
                caption='Figure 1: Vegetation Cover (NDVI) Mapping - Concentrated stress observed in high salinity zones.',
                use_container_width=True  # تاخد عرض العمود الأوسط فقط بدل عرض الشاشة كاملة
            )
        st.info("📊 **NDVI Impact Key Insight:** Affected + Low + Sparse vegetation covers around **244.2 feddans** (~50% of the total study area).")
    else:
        st.warning("⚠️ NDVI image file not found in the project directory.")

with tab_salinity:
    salinity_img = find_and_load_image('salinity')
    if salinity_img is not None:
        img_col1, img_col2, img_col3 = st.columns([1, 3, 1])
        with img_col2:
            st.image(
                salinity_img,
                caption='Figure 2: Soil Salinity Mapping (NDSI) - Direct driver of plant growth limitation and yield loss.',
                use_container_width=True
            )
        st.warning("📉 **NDSI Root Cause Key Insight:** High & Severe Salinity areas (Zone 3 + Zone 4) reach **341 feddans** (~54% of the total area).")
    else:
        st.warning("⚠️ Salinity map image file not found in the project directory.")

st.markdown("---")
st.success("✅ Decision Engine Running Efficiently - All Recommendations Based on Egyptian Research")
st.caption("DRY2LIFE © 2026 | Bio-Digital Intelligence | Egyptian Engineering Group | Phase 2 Complete")