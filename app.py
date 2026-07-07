import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.io as pio
import numpy as np
from datetime import timedelta
from PIL import Image
import os
import warnings
warnings.filterwarnings('ignore')

# Make every Plotly chart in the app use the dark template by default
pio.templates.default = "plotly_dark"

# ============================================
# 1. Page Setup
# ============================================
st.set_page_config(page_title="DRY2LIFE - Bio-Digital Intelligence", layout="wide")

# ============================================
# 2. Custom CSS - Dark Theme (High Contrast & Professional Finish)
# ============================================
DARK_BG = "#0F172A"        # الخلفية الأساسية (كحلي داكن عميق)
CARD_BG = "#1E293B"        # خلفية الكروت والفريمات لتمييزها عن الصفحة
TEXT_MAIN = "#F8FAFC"      # لون النصوص الأساسية (أبيض ناصع)
TEXT_MUTED = "#94A3B8"     # لون النصوص الفرعية والتوضيحية
ACCENT = "#10B981"         # اللون الأخضر المميز للمنصة (الـ Bio-Tech)
ACCENT_BLUE = "#38BDF8"    # اللون الأزرق الفاتح للعناوين

st.markdown(f"""
<style>
    /* تكبير نصوص الفقرات، القوائم، والتحكم الجانبي */
    p, li, .stMarkdown, .stText {{
        font-family: 'Inter', 'Segoe UI', sans-serif !important;
        font-size: 18px !important; /* تم زيادة حجم الخط من 16 إلى 18 */
        color: {TEXT_MAIN} !important;
        line-height: 1.6 !important;
    }}

    /* تكبير نصوص اللابيلز (Labels) الخاصة بالسلايدرز والمدخلات */
    label, .stWidget label p {{
        font-size: 16px !important; /* زيادة حجم عناوين المدخلات في الشريط الجانبي */
        font-weight: 600 !important;
        color: {TEXT_MAIN} !important;
    }}

    /* استثناء عناصر التحكم التفاعلية */
    .stCheckbox label, .stRadio label, .stSelectbox label, .stSlider label {{
        color: {TEXT_MAIN} !important;
    }}

    /* ضبط خلفية التطبيق بالكامل */
    .stApp {{
        background-color: {DARK_BG} !important;
    }}

    /* تكبير العناوين الرئيسية والفرعية بشكل احترافي */
    h1 {{
        color: {ACCENT_BLUE} !important;
        font-size: 40px !important; /* تم زيادة حجم العنوان الرئيسي من 32 إلى 40 */
        font-weight: 800 !important;
        margin-bottom: 10px !important;
    }}
    h2 {{
        color: {ACCENT_BLUE} !important;
        font-size: 28px !important; /* تم زيادة حجم عناوين الأقسام من 24 إلى 28 */
        font-weight: 700 !important;
        margin-top: 30px !important;
        margin-bottom: 20px !important;
        border-bottom: 2px solid #334155;
        padding-bottom: 8px;
    }}
    h3 {{
        color: {TEXT_MAIN} !important;
        font-size: 22px !important; /* تم زيادة حجم العناوين الداخلية من 19 إلى 22 */
        font-weight: 600 !important;
        margin-top: 20px !important;
    }}

    /* كروت المؤشرات الحيوية (Metrics Widgets) */
    .stMetric {{
        background-color: {CARD_BG} !important;
        padding: 18px !important;
        border-radius: 12px !important;
        border: 1px solid #334155 !important;
        box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1) !important;
        transition: transform 0.2s ease, border-color 0.2s ease;
    }}
    .stMetric:hover {{
        transform: translateY(-2px);
        border-color: {ACCENT_BLUE} !important;
    }}
    .stMetric label {{
        color: {TEXT_MUTED} !important;
        font-size: 14px !important; /* زيادة طفيفة لعناوين الكروت */
        font-weight: 600 !important;
        text-transform: uppercase;
        letter-spacing: 0.5px;
    }}
    .stMetric div[data-testid="stMetricValue"] {{
        color: {TEXT_MAIN} !important;
        font-size: 30px !important; /* زيادة حجم الأرقام داخل الكروت من 26 إلى 30 */
        font-weight: 700 !important;
    }}

    /* الصناديق التنبيهية والمعلوماتية */
    div[data-testid="stInfo"], div[data-testid="stWarning"], div[data-testid="stError"], div[data-testid="stSuccess"] {{
        background-color: {CARD_BG} !important;
        border-radius: 8px !important;
        padding: 15px !important;
    }}
    div[data-testid="stInfo"] p, div[data-testid="stSuccess"] p, div[data-testid="stWarning"] p, div[data-testid="stError"] p {{
        font-size: 17px !important; /* زيادة حجم نصوص التنبيهات والـ Alerts */
    }}
    div[data-testid="stInfo"] {{ border-left: 5px solid {ACCENT_BLUE} !important; }}
    div[data-testid="stWarning"] {{ border-left: 5px solid #F59E0B !important; }}
    div[data-testid="stError"] {{ border-left: 5px solid #EF4444 !important; }}
    div[data-testid="stSuccess"] {{ border-left: 5px solid {ACCENT} !important; }}

    /* الشريط الجانبي */
    [data-testid="stSidebar"] {{
        background-color: {CARD_BG} !important;
    }}
    [data-testid="stSidebar"] label, [data-testid="stSidebar"] p {{
        font-size: 15px !important;
    }}

    /* علامات التبويب (Tabs) */
    button[data-baseweb="tab"] p {{
        color: {TEXT_MUTED} !important;
        font-size: 17px !important; /* زيادة خط عناوين الخرائط NDVI و NDSI */
        font-weight: 600 !important;
    }}
    button[aria-selected="true"] {{
        border-bottom-color: {ACCENT} !important;
    }}
    button[aria-selected="true"] p {{
        color: {ACCENT} !important;
    }}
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
st.markdown("<h2>🎥 IoT Device Simulation - Real-time Monitoring</h2>", unsafe_allow_html=True)

with st.expander("📡 Click to watch IoT sensors simulation", expanded=True):
    v_col1, v_col2, v_col3 = st.columns([1, 2, 1])
    with v_col2:
        try:
            st.video("iot_simulation.mp4")
            st.caption("Simulation of sensor readings (Temperature - Humidity - Salinity) sent from the field")
        except Exception:
            st.warning("⚠️ Video file 'iot_simulation.mp4' not found. Ensure the video is placed in the root directory.")

# ============================================
# 5. Load Egyptian Research Data
# ============================================
@st.cache_data
def load_data():
    try:
        df = pd.read_csv("dry2life_research_data.csv", on_bad_lines='skip')
        if df.empty:
            raise ValueError("Data file is empty")
        return df
    except (FileNotFoundError, ValueError, pd.errors.ParserError):
        # المحاكاة الافتراضية الذكية المتوافقة مع البحث العلمي لـ DRY2LIFE
        data = {
            'salinity_dsm': [0, 2, 4, 6, 8, 10, 12, 0, 2, 4, 6, 8, 10, 12],
            'root_length_cm': [17, 15.5, 14, 12, 10, 8, 6, 17, 16.5, 15.8, 14.5, 13, 11, 9.5],
            'treatment': ['Control'] * 7 + ['PGPR Treated'] * 7,
            'grain_yield_tha': [4.8, 4.5, 4.0, 3.2, 2.5, 1.8, 1.2, 4.8, 4.7, 4.5, 4.2, 3.9, 3.5, 3.0]
        }
        return pd.DataFrame(data)

df = load_data()

# ============================================
# 5b. Load Field Sensor Time Series
# ============================================
@st.cache_data
def load_simulated_series():
    try:
        df_sim = pd.read_csv("simulated_data.csv")
        if df_sim.empty or 'timestamp' not in df_sim.columns:
            raise ValueError("Invalid simulated_data.csv schema")
        df_sim['timestamp'] = pd.to_datetime(df_sim['timestamp'])
        df_sim = df_sim.sort_values('timestamp')
        return df_sim
    except (FileNotFoundError, ValueError, pd.errors.ParserError) as e:
        raise FileNotFoundError(f"Missing required sensor files: {str(e)}")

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
    growth_stage = st.selectbox("🌱 Growth Stage", ["Establishment", "Tillering", "Stem Elongation", "Flowering", "Maturity"])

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
def estimate_yield(salinity_val, has_pgpr=True):
    base_yield = 11.5
    if has_pgpr:
        reduction = max(0, (salinity_val - 3.5) * 0.05)
    else:
        reduction = max(0, (salinity_val - 3.5) * 0.15)
    estimated = base_yield * (1 - min(reduction, 0.8))
    return max(0.5, round(estimated, 1))

yield_with_pgpr = estimate_yield(salinity, True)
yield_without_pgpr = estimate_yield(salinity, False)
yield_improvement = round(((yield_with_pgpr - yield_without_pgpr) / yield_without_pgpr) * 100, 1) if yield_without_pgpr > 0 else 0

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

with col1:
    st.markdown("## 📊 Current Status")

    m1, m2, m3 = st.columns(3)
    with m1:
        st.metric("🧂 Salinity", f"{salinity} dS/m")
    with m2:
        st.metric("💧 Moisture", f"{moisture}%")
    with m3:
        st.metric("🌡️ Temperature", f"{temperature}°C")

    st.markdown(f"""
    <div style="background-color: {CARD_BG}; padding: 15px; border-radius: 10px; border: 1px solid #334155; margin: 15px 0; line-height: 1.6;">
        <span style="color: {TEXT_MUTED}; font-size: 14px; font-weight: bold;">FIELD METADATA</span><br>
        <b style="color: {TEXT_MAIN};">🏞️ Soil Type:</b> {soil_type}<br>
        <b style="color: {TEXT_MAIN};">🌱 Growth Stage:</b> {growth_stage}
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

with col2:
    st.markdown("## 📈 Research Analytics")
    st.markdown("### PGPR Effect on Root Growth")
    fig_root = px.line(
        df, x="salinity_dsm", y="root_length_cm", color="treatment",
        title="Salinity Effect on Root Length",
        labels={"salinity_dsm": "Salinity (dS/m)", "root_length_cm": "Root Length (cm)", "treatment": "Treatment"}
    )
    fig_root.update_layout(height=350, margin=dict(t=30, b=10, l=10, r=10))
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
    fig_yield.update_layout(height=350, margin=dict(t=30, b=10, l=10, r=10), xaxis_title="Salinity (dS/m)", yaxis_title="Yield (ton/ha)")
    st.plotly_chart(fig_yield, use_container_width=True)

# ============================================
# ========== PHASE 2 - SMART ENGINE ==========
# ============================================
st.markdown("---")
st.markdown("<h2>🚀 Phase 2: Smart Decision Engine</h2>", unsafe_allow_html=True)

# ============================================
# 11. Smart Alerts
# ============================================
st.markdown("### ⚠️ Alerts & Recommendations")
alert_count = 0

if salinity > 8:
    st.error("🔴 **URGENT!** Salinity too high (>8 dS/m) - Soil flushing recommended immediately!")
    alert_count += 1
elif salinity > 6:
    st.warning("🟡 **Alert:** Salinity increasing - Apply PGPR this week")
    alert_count += 1
else:
    st.success("✅ Salinity at safe level")

if moisture < 30:
    st.error("🔴 **URGENT!** Moisture critically low - Immediate irrigation required!")
    alert_count += 1
elif moisture < 45 and growth_stage in ["Tillering", "Flowering"]:
    st.warning("🟡 **Alert:** Low moisture at critical stage - Irrigate within 48 hours")
    alert_count += 1
else:
    st.success("✅ Moisture level adequate")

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

# ============================================
# 12. Time Series Data (Weekly Trend Analysis)
# ============================================
st.markdown("---")
st.markdown("## 📅 Soil Condition - Last 7 Days")

try:
    df_sim = load_simulated_series()
    last_date = df_sim['timestamp'].max()
    week_ago = last_date - pd.Timedelta(days=7)
    df_week = df_sim[df_sim['timestamp'] >= week_ago]

    if df_week.empty:
        df_week = df_sim

    col_t1, col_t2 = st.columns(2)
    with col_t1:
        fig_sim_salinity = px.line(df_week, x='timestamp', y='salinity_EC_dSm', title="📈 Salinity Trend (Last 7 Days)", labels={"timestamp": "Date/Time", "salinity_EC_dSm": "Salinity (dS/m)"})
        fig_sim_salinity.update_layout(height=320)
        st.plotly_chart(fig_sim_salinity, use_container_width=True)
    with col_t2:
        fig_sim_humidity = px.line(df_week, x='timestamp', y='humidity_%', title="💧 Soil Moisture Trend (Last 7 Days)", labels={"timestamp": "Date/Time", "humidity_%": "Moisture (%)"})
        fig_sim_humidity.update_layout(height=320)
        st.plotly_chart(fig_sim_humidity, use_container_width=True)

    if 'system_decision' in df_week.columns:
        st.markdown("### 🤖 System Decisions (Last 7 Days)")
        decisions_count = df_week['system_decision'].value_counts().reset_index()
        decisions_count.columns = ['Decision', 'Count']
        st.dataframe(decisions_count, use_container_width=True, hide_index=True)

    with st.expander("📋 Last 10 Field Readings"):
        st.dataframe(df_sim.tail(10), use_container_width=True)

except (FileNotFoundError, ValueError, AttributeError):
    st.warning("⚠️ Field time-series file not detected. Displaying algorithmic predictive simulation matrix.")
    days = ['Sun', 'Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat']
    rng = np.random.default_rng(seed=42)
    weekly_salinity = [max(0, round(salinity + rng.uniform(-0.5, 0.5), 1)) for _ in range(7)]
    weekly_moisture = [max(20, min(80, round(moisture + rng.uniform(-5, 5)))) for _ in range(7)]

    col_t1, col_t2 = st.columns(2)
    with col_t1:
        fig_fallback = px.line(x=days, y=weekly_salinity, title="Salinity Trend (Simulated - Live Feed Dashboard)")
        fig_fallback.add_scatter(x=days, y=weekly_salinity, mode='lines+markers', name="Salinity")
        fig_fallback.update_layout(height=320, xaxis_title="Day", yaxis_title="Salinity (dS/m)")
        st.plotly_chart(fig_fallback, use_container_width=True)
    with col_t2:
        fig_fallback2 = px.line(x=days, y=weekly_moisture, title="Moisture Trend (Simulated - Live Feed Dashboard)")
        fig_fallback2.add_scatter(x=days, y=weekly_moisture, mode='lines+markers', name="Moisture")
        fig_fallback2.update_layout(height=320, xaxis_title="Day", yaxis_title="Moisture (%)")
        st.plotly_chart(fig_fallback2, use_container_width=True)

# ============================================
# 13. Advanced Analysis & Precise Recommendations
# ============================================
st.markdown("---")
with st.expander("📊 Advanced Analysis - Precision Recommendations"):
    base_need = water_requirements.get(growth_stage, 500) / 4
    temp_factor = 1.3 if temperature > 38 else (1.15 if temperature > 30 else 1.0)
    humidity_factor = 1 - (humidity / 200)
    weekly_need = max(50, min(150, round(base_need * temp_factor * humidity_factor)))

    col_x, col_y = st.columns(2)
    with col_x:
        st.markdown("### 💧 Advanced Irrigation Recommendations")
        st.markdown(f"""
        - **Weekly Water Requirement:** {weekly_need} mm
        - **Weekly Irrigations:** {max(1, round(weekly_need / 40))}
        - **Best Time to Irrigate:** {"🌅 Early Morning" if temperature < 30 else "🌙 Evening"}
        - **Irrigation Type:** {"Drip Irrigation" if soil_type in ["Sandy", "Loamy"] else "Surface Irrigation"}
        """)
    with col_y:
        st.markdown("### 🧬 Advanced PGPR Recommendations")
        pgpr_dose = "Not required" if salinity < 4 else ("2 L/feddan" if salinity < 8 else "4 L/feddan")
        pgpr_freq = "-" if salinity < 4 else ("Every 2 weeks" if salinity < 8 else "Weekly")
        st.markdown(f"""
        - **Recommended Dose:** {pgpr_dose}
        - **Frequency:** {pgpr_freq}
        - **Bio-agent:** Stutzerimonas stutzeri
        - **Treatment Duration:** Until salinity drops below 6 dS/m
        """)

    st.markdown("### 📈 Expected Improvement After 30 Days Treatment")
    expected_improvement = "30-40%" if salinity < 8 else "50-60%"
    improvement_color = "🟢" if salinity < 8 else "🟡"
    progress_val = 0.35 if salinity < 8 else 0.55
    st.markdown(f"{improvement_color} **Expected Grain Yield Improvement:** {expected_improvement}")
    st.progress(progress_val)

# ============================================
# 14. LSTM Forecasting Engine
# ============================================
st.markdown("---")
st.markdown("<h2>🤖 LSTM Multi-Step Forecast (Next 7 Days)</h2>", unsafe_allow_html=True)

LOOKBACK = 7
FORECAST_DAYS = 7
SEED = 42

def make_fallback_forecast(df_sim_data: pd.DataFrame):
    df_sim_data = df_sim_data.sort_values('timestamp')
    if df_sim_data.empty or len(df_sim_data) < 2:
        last_date = pd.Timestamp.now()
        predictions = np.full(FORECAST_DAYS, salinity)
        future_dates = [last_date + timedelta(days=i + 1) for i in range(FORECAST_DAYS)]
        return np.array(future_dates), np.array(predictions), "Flat Trend (No Data)"

    last_vals = df_sim_data['salinity_EC_dSm'].tail(14).values
    last_date = df_sim_data['timestamp'].max()
    if len(last_vals) < 2:
        predictions = np.full(FORECAST_DAYS, last_vals[-1] if len(last_vals) else salinity)
    else:
        coeffs = np.polyfit(np.arange(len(last_vals)), last_vals, 1)
        predictions = np.poly1d(coeffs)(np.arange(len(last_vals), len(last_vals) + FORECAST_DAYS))
    predictions = np.clip(predictions, 0, None)
    future_dates = [last_date + timedelta(days=i + 1) for i in range(FORECAST_DAYS)]
    return np.array(future_dates), predictions, "Linear Trend (Fallback)"

@st.cache_resource(show_spinner=False)
def train_lstm_cached(scaled_data, lookback: int):
    try:
        import tensorflow as tf
        from tensorflow.keras.models import Sequential
        from tensorflow.keras.layers import LSTM, Dense
        from tensorflow.keras.callbacks import EarlyStopping
    except ImportError:
        raise ImportError("TensorFlow not detected.")

    tf.random.set_seed(SEED)
    np.random.seed(SEED)

    if len(scaled_data) <= lookback:
        raise ValueError("Insufficient lookback dimensions.")

    X, y = [], []
    for i in range(lookback, len(scaled_data)):
        X.append(scaled_data[i - lookback:i, 0])
        y.append(scaled_data[i, 0])
    X = np.array(X).reshape((len(X), lookback, 1))
    y = np.array(y)

    early_stop = EarlyStopping(monitor='loss', patience=5, restore_best_weights=True)

    model = Sequential([
        LSTM(50, activation='relu', input_shape=(lookback, 1)),
        Dense(1)
    ])
    model.compile(optimizer='adam', loss='mse')
    model.fit(X, y, epochs=20, batch_size=16, verbose=0, callbacks=[early_stop])
    return model

def run_lstm_forecast(df_sim_data: pd.DataFrame):
    try:
        from sklearn.preprocessing import MinMaxScaler
    except ImportError:
        raise ImportError("scikit-learn not available.")

    df_sim_data = df_sim_data.sort_values('timestamp')
    data = df_sim_data[['salinity_EC_dSm']].values.astype('float32')

    if len(data) <= LOOKBACK:
        raise ValueError("Dataframe too small for LSTM computation loop.")

    scaler = MinMaxScaler(feature_range=(0, 1))
    scaled_data = scaler.fit_transform(data)

    model = train_lstm_cached(scaled_data, LOOKBACK)

    last_sequence = scaled_data[-LOOKBACK:].reshape(1, LOOKBACK, 1)
    predictions_scaled = []
    for _ in range(FORECAST_DAYS):
        pred = model.predict(last_sequence, verbose=0)
        predictions_scaled.append(pred[0, 0])
        last_sequence = np.append(last_sequence[0, 1:, 0], pred[0, 0]).reshape(1, LOOKBACK, 1)

    predictions = scaler.inverse_transform(np.array(predictions_scaled).reshape(-1, 1)).flatten()
    future_dates = np.array([df_sim_data['timestamp'].max() + timedelta(days=i + 1) for i in range(FORECAST_DAYS)])
    return future_dates, np.clip(predictions, 0, None), "LSTM Engine"

# --- Execute Forecast ---
forecast_fallback_warning = False
try:
    df_sim_forecast = load_simulated_series()
    try:
        future_dates, predictions, method_used = run_lstm_forecast(df_sim_forecast)
    except (ImportError, ValueError, Exception) as e:
        forecast_fallback_warning = True
        future_dates, predictions, method_used = make_fallback_forecast(df_sim_forecast)

    df_future = pd.DataFrame({
        'Date': [pd.Timestamp(d).strftime('%b %d') for d in future_dates],
        'Predicted Salinity (dS/m)': [round(v, 2) for v in predictions]
    })

    fig_lstm = px.line(df_future, x='Date', y='Predicted Salinity (dS/m)', title=f'Predicted Soil Salinity (Next 7 Days) - {method_used}')
    fig_lstm.add_scatter(x=df_future['Date'], y=df_future['Predicted Salinity (dS/m)'], mode='lines+markers', name='Predicted')
    fig_lstm.update_layout(height=350)
    st.plotly_chart(fig_lstm, use_container_width=True)

    decisions_list = ["⚠️ PGPR + IRR ON" if v > 8 else ("🔹 IRRIGATE NOW" if v > 6 else "✅ SYSTEM OK") for v in predictions]
    df_decisions = pd.DataFrame({'Date': df_future['Date'], 'Predicted Salinity': df_future['Predicted Salinity (dS/m)'], 'Decision': decisions_list})
    st.dataframe(df_decisions, use_container_width=True, hide_index=True)

except Exception:
    # السلوك التراجعي الشامل الفوري لضمان عدم توقف الواجهة نهائياً
    future_dates = [pd.Timestamp.now() + timedelta(days=i + 1) for i in range(FORECAST_DAYS)]
    predictions = np.full(FORECAST_DAYS, salinity)
    df_future = pd.DataFrame({
        'Date': [d.strftime('%b %d') for d in future_dates],
        'Predicted Salinity (dS/m)': [round(v, 2) for v in predictions]
    })
    fig_lstm = px.line(df_future, x='Date', y='Predicted Salinity (dS/m)', title='Predicted Soil Salinity (Next 7 Days) - Baseline Engine')
    fig_lstm.update_layout(height=350)
    st.plotly_chart(fig_lstm, use_container_width=True)
    
    decisions_list = ["✅ SYSTEM OK" if v <= 6 else ("🔹 IRRIGATE NOW" if v <= 8 else "⚠️ PGPR + IRR ON") for v in predictions]
    df_decisions = pd.DataFrame({'Date': df_future['Date'], 'Predicted Salinity': df_future['Predicted Salinity (dS/m)'], 'Decision': decisions_list})
    st.dataframe(df_decisions, use_container_width=True, hide_index=True)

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
st.markdown("<h2>🛰️ Remote Sensing & GIS Analysis (West Minya Case Study)</h2>", unsafe_allow_html=True)
st.markdown("🔬 **Scientific Evidence:** Analyzing the strong correlation between soil salinity layers and vegetation stress using Sentinel-2 satellite imagery.")

def find_and_load_image(keyword):
    """البحث المتقدم الذكي عن صور مشروع DRY2LIFE المرفوعة"""
    keyword_lower = keyword.lower()
    search_folders = ['.', 'screenshots', 'images']
    for folder in search_folders:
        if not os.path.exists(folder):
            continue
        try:
            files = os.listdir(folder)
            # خطوة ذكية: البحث أولاً عن ملف الاسكرين شوت الشامل إذا لم تتوفر الصور المنفصلة
            for file in sorted(files):
                if (keyword_lower in file.lower() or 'screenshot' in file.lower()) and file.lower().endswith(('.png', '.jpg', '.jpeg')):
                    return Image.open(os.path.join(folder, file))
        except OSError:
            continue
    return None

tab_ndvi, tab_salinity_map = st.tabs(["🌱 Vegetation Health Map (NDVI)", "🧂 Soil Salinity Map (NDSI)"])

with tab_ndvi:
    ndvi_img = find_and_load_image('ndvi')
    if ndvi_img is not None:
        img_col1, img_col2, img_col3 = st.columns([1, 3, 1])
        with img_col2:
            st.image(ndvi_img, caption='Figure 1: Vegetation Cover (NDVI) Mapping - West Minya Study Area', use_container_width=True)
        st.info("📊 **NDVI Impact Key Insight:** Affected + Low + Sparse vegetation covers around **244.2 feddans** (~50% of the total study area).")
    else:
        st.warning("⚠️ NDVI spatial matrix layout asset missing.")

with tab_salinity_map:
    salinity_img = find_and_load_image('salinity')
    if salinity_img is not None:
        img_col1, img_col2, img_col3 = st.columns([1, 3, 1])
        with img_col2:
            st.image(salinity_img, caption='Figure 2: Soil Salinity Mapping (NDSI) - Direct driver of yield loss.', use_container_width=True)
        st.warning("📉 **NDSI Root Cause Key Insight:** High & Severe Salinity areas (Zone 3 + Zone 4) reach **341 feddans** (~54% of the total area).")
    else:
        st.warning("⚠️ NDSI spatial salinity classification asset missing.")

# ============================================
# 17. Footer
# ============================================
st.markdown("---")
st.success("✅ Decision Engine Running Efficiently - All Recommendations Based on Egyptian Research")
st.caption("DRY2LIFE © 2026 | Bio-Digital Intelligence | Egyptian Engineering Group | Phase 2 Complete")