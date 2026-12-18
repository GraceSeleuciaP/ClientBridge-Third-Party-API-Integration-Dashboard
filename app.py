from datetime import datetime, timezone
import streamlit as st
from clientbridge.api_client import ApiClient, ApiClientError
from clientbridge.config import load_config

st.set_page_config(page_title="ClientBridge | Operations", page_icon="🌦️", layout="wide")
st.markdown("""<style>
.block-container{padding-top:2rem;max-width:1280px}
[data-testid="stMetric"]{background:#f5f7fb;padding:16px;border:1px solid #e6eaf2;border-radius:12px}
.hero{padding:24px 28px;border-radius:16px;background:linear-gradient(120deg,#101d38,#234c73);color:white;margin-bottom:20px}
.hero h1{color:white;margin:0}.muted{color:#667085}
</style>""", unsafe_allow_html=True)
st.markdown('<div class="hero"><h1>ClientBridge</h1><p>Northstar Travel Operations · Live destination weather</p></div>',unsafe_allow_html=True)
try:
    config=load_config("config.json")
except ValueError as exc:
    st.error(f"Configuration error: {exc}"); st.stop()
client=ApiClient()
if "weather_results" not in st.session_state: st.session_state.weather_results=[]
if st.button("↻ Refresh data", type="primary"):
    results=[]
    with st.spinner("Fetching destination conditions…"):
        for item in config["items"]:
            try:
                data=client.get_current_weather(item["city"],config["preferences"].get("units","celsius"))
                results.append({"city":item["city"],"data":data,"error":None})
            except ApiClientError as exc:
                results.append({"city":item["city"],"data":None,"error":str(exc)})
    st.session_state.weather_results=results
    st.session_state.last_updated=datetime.now(timezone.utc).isoformat(timespec="seconds")
if not st.session_state.weather_results:
    st.info("Select **Refresh data** to load live weather for the configured destinations.")
else:
    results=st.session_state.weather_results
    ok=sum(r["data"] is not None for r in results)
    a,b,c=st.columns(3); a.metric("Tracked destinations",len(results)); b.metric("Healthy responses",ok); c.metric("Needs attention",len(results)-ok)
    st.caption("Last updated (UTC): "+st.session_state.get("last_updated","Not yet refreshed"))
    for r in results:
        with st.container(border=True):
            left,right=st.columns([3,1])
            left.subheader(r["city"])
            if r["data"]:
                d=r["data"]; left.write(f"**{d['temperature']}°** · Feels like {d['feels_like']}° · Humidity {d['humidity']}% · Wind {d['wind_speed']} km/h")
                left.caption(f"{d.get('country','')} · Provider time: {d.get('time','—')}")
                right.success("Live")
            else:
                left.error("Unable to refresh this destination: "+r["error"])
                right.warning("Unavailable")
st.divider()
with st.expander("About this dashboard"):
    st.write(config.get("scenario","Config-driven weather monitoring for client operations."))
    st.caption("Edit config.json to add or remove destinations. Each row is isolated so a single failure does not stop the dashboard.")
