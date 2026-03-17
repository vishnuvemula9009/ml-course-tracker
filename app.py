import streamlit as st
import json
import os
from datetime import date, timedelta
from course_data import COURSE_SECTIONS, TOTAL_LECTURES
from collections import defaultdict

# Website Config 
st.set_page_config(
    page_title="ML Course Tracker",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="collapsed",
)

DATA_FILE = "tracker_data.json"


#  Functions
def load_data():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r") as f:
            return json.load(f)
    return {
        "completed": {},
        "notes": {},
        "logs": [],
        "target_date": None,
        "daily_target_mins": 60,
    }

def save_data(d):
    with open(DATA_FILE, "w") as f:
        json.dump(d, f, indent=2)

def section_progress(data, sec):
    total = len(sec["lectures"])
    done = sum(
        1 for i in range(total)
        if data["completed"].get(f"{sec['id']}:{i}", False)
    )
    return done, total

def overall_progress(data):
    done = sum(1 for v in data["completed"].values() if v)
    return done, TOTAL_LECTURES

def get_streak(data):
    logged_dates = sorted(
        {log["date"] for log in data["logs"]},
        reverse=True
    )
    if not logged_dates:
        return 0
    streak = 0
    check = date.today()
    for d in logged_dates:
        if d == check.isoformat():
            streak += 1
            check -= timedelta(days=1)
        else:
            break
    return streak

#  Load data
if "data" not in st.session_state:
    st.session_state.data = load_data()

data = st.session_state.data

done, total = overall_progress(data)
pct = int(done / total * 100) if total else 0
streak = get_streak(data)

#  Header 
st.markdown("## 🧠 ML Course Tracker")
st.markdown("*Complete Data Science, ML, DL, NLP Bootcamp — Krish Naik*")
st.markdown("")

# Tabs 
tab1, tab2, tab3, tab4 = st.tabs([
    "📊 Dashboard",
    "📚 Sections",
    "📝 Daily Log",
    "⚙️ Settings"
])


#Tab1 :- Dashboard
with tab1:
    st.markdown("### 📊 Dashboard")

    # 4 metric cards
    c1, c2, c3, c4 = st.columns(4)

    with c1:
        st.metric("Lectures Done", done)

    with c2:
        st.metric("Progress", f"{pct}%")

    with c3:
        st.metric("Streak", f"🔥 {streak} days")

    with c4:
        secs_done = sum(
            1 for s in COURSE_SECTIONS
            if section_progress(data, s)[0] == len(s["lectures"])
        )
        st.metric("Sections Done", f"{secs_done}/{len(COURSE_SECTIONS)}")

    # Overall progress bar
    st.markdown("---")
    st.markdown(f"**Course Completion — {done}/{total} lectures ({pct}%)**")
    st.progress(pct / 100)

    # Section overview grid
    st.markdown("---")
    st.markdown("### Section Overview")

    cols = st.columns(2)
    for i, sec in enumerate(COURSE_SECTIONS):
        d, t = section_progress(data, sec)
        p = int(d / t * 100) if t else 0
        with cols[i % 2]:
            st.markdown(f"**§{sec['id']}. {sec['section']}**")
            st.progress(p / 100)
            st.caption(f"{d}/{t} lectures · {p}%")
    st.markdown("---")
    st.markdown("### 📊 Weekly Study Chart")

    # Build a dict of date -> total minutes for last 7 days
    today = date.today()
    week_dates = [(today - timedelta(days=i)).isoformat() for i in range(6, -1, -1)]
    mins_per_day = defaultdict(int)

    for log in data["logs"]:
        if log["date"] in week_dates:
            mins_per_day[log["date"]] += log.get("minutes", 0)

    # Build chart data
    chart_data = {
        "Day": [d[-5:] for d in week_dates],
        "Minutes": [mins_per_day[d] for d in week_dates],
    }

    import pandas as pd
    df = pd.DataFrame(chart_data)
    st.bar_chart(df.set_index("Day"))

    # Recent activity
    st.markdown("---")
    st.markdown("### 📅 Recent Activity")

    if not data["logs"]:
        st.info("No study sessions logged yet. Go to Daily Log to add one!")
    else:
        for log in sorted(data["logs"], key=lambda x: x["date"], reverse=True)[:5]:
            st.markdown(f"**{log['date']}** · ⏱ {log.get('minutes', 0)} mins")
            st.markdown(f"{log['text']}")
            st.markdown("---")


#Tab 2:- Sections
with tab2:
    st.markdown("### 📚 Course Sections")
    st.markdown("Check off lectures as you complete them.")
    st.markdown("")

    filter_opt = st.selectbox(
        "Filter sections",
        ["All Sections", "In Progress", "Completed", "Not Started"]
    )

    for sec in COURSE_SECTIONS:
        d, t = section_progress(data, sec)
        p = int(d / t * 100) if t else 0

        if filter_opt == "Completed" and d != t:
            continue
        if filter_opt == "Not Started" and d > 0:
            continue
        if filter_opt == "In Progress" and (d == 0 or d == t):
            continue

        icon = "✅" if d == t else ("🔵" if d > 0 else "⭕")

        with st.expander(
            f"{icon} §{sec['id']}. {sec['section']} — {d}/{t} ({p}%)",
            expanded=(0 < d < t)
        ):
            st.progress(p / 100)

            st.markdown("**Lectures:**")
            changed = False

            for idx, lec in enumerate(sec["lectures"]):
                key = f"{sec['id']}:{idx}"
                current = data["completed"].get(key, False)
                val = st.checkbox(lec, value=current, key=f"cb_{key}")

                if val != current:
                    data["completed"][key] = val
                    changed = True

            st.markdown("**My Notes:**")
            note_key = str(sec["id"])
            current_note = data["notes"].get(note_key, "")
            new_note = st.text_area(
                "Notes",
                value=current_note,
                height=80,
                key=f"note_{sec['id']}",
                label_visibility="collapsed",
                placeholder="Write your key takeaways, questions, resources..."
            )

            if new_note != current_note:
                data["notes"][note_key] = new_note
                changed = True

            if changed:
                save_data(data)
                st.session_state.data = data
                st.rerun()

# Daily log tab

with tab3:
    st.markdown("### 📝 Daily Study Log")
    st.markdown("")

    col1, col2 = st.columns([1.5, 1])
    st.markdown("#### ⏱️ Study Timer")

    timer_col1, timer_col2, timer_col3 = st.columns([1, 1, 2])

    with timer_col1:
        timer_mins = st.number_input(
            "Set minutes",
            min_value=1,
            max_value=180,
            value=25,
            step=5
        )

    with timer_col2:
        st.markdown("<br>", unsafe_allow_html=True)
        start_timer = st.button("▶️ Start Timer")

    with timer_col3:
        if start_timer:
            total_seconds = timer_mins * 60
            timer_placeholder = st.empty()

            for seconds_left in range(total_seconds, -1, -1):
                mins_left = seconds_left // 60
                secs_left = seconds_left % 60
                timer_placeholder.markdown(
                    f"### ⏳ {mins_left:02d}:{secs_left:02d} remaining"
                )
                if seconds_left > 0:
                    import time
                    time.sleep(1)

            timer_placeholder.markdown("### 🎉 Time's up! Don't forget to log your session below!")
            st.markdown("""
                <script>
                    function playBeep() {
                        var context = new AudioContext();
                        var oscillator = context.createOscillator();
                        var gainNode = context.createGain();

                        oscillator.connect(gainNode);
                        gainNode.connect(context.destination);

                        oscillator.type = 'sine';
                        oscillator.frequency.value = 880;
                        gainNode.gain.value = 1;

                        oscillator.start(context.currentTime);
                        oscillator.stop(context.currentTime + 0.3);

                        setTimeout(function() {
                            oscillator2 = context.createOscillator();
                            oscillator2.connect(gainNode);
                            oscillator2.type = 'sine';
                            oscillator2.frequency.value = 1100;
                            oscillator2.start(context.currentTime);
                            oscillator2.stop(context.currentTime + 0.3);
                        }, 400);

                        setTimeout(function() {
                            oscillator3 = context.createOscillator();
                            oscillator3.connect(gainNode);
                            oscillator3.type = 'sine';
                            oscillator3.frequency.value = 1320;
                            oscillator3.start(context.currentTime);
                            oscillator3.stop(context.currentTime + 0.5);
                        }, 800);
                    }
                    playBeep();
                </script>
            """, unsafe_allow_html=True)

    st.markdown("---")

    with col1:
        st.markdown("#### Log Today's Session")

        session_text = st.text_area(
            "What did you study today?",
            height=120,
            placeholder="e.g. Completed Logistic Regression, understood decision boundaries..."
        )

        mins = st.slider(
            "⏱ Study time (minutes)",
            min_value=0,
            max_value=300,
            value=60,
            step=15
        )

        mood = st.select_slider(
            "Confidence level today",
            options=["😕 Confused", "😐 Getting there", "🙂 Understood", "😎 Nailed it"]
        )

        if st.button("💾 Save Log", use_container_width=True):
            if session_text.strip():
                data["logs"].append({
                    "date": date.today().isoformat(),
                    "text": session_text.strip(),
                    "minutes": mins,
                    "mood": mood,
                })
                st.session_state.data = data
                st.success("✅ Session logged!")
            else:
                st.warning("Please write what you studied first!")

    with col2:
        st.markdown("#### 📈 Stats")

        total_mins = sum(l.get("minutes", 0) for l in data["logs"])
        total_hrs = round(total_mins / 60, 1)

        st.metric("Total Study Time", f"{total_hrs}h")
        st.metric("Sessions Logged", len(data["logs"]))
        st.metric("Current Streak", f"🔥 {streak} days")

        st.markdown("---")


    st.markdown("### 📅 All Study Logs")

    if not st.session_state.data["logs"]:
        st.info("No logs yet — add your first session above!")
    else:
        for i, log in enumerate(
            sorted(
                range(len(st.session_state.data["logs"])),
                key=lambda x: st.session_state.data["logs"][x]["date"],
                reverse=True
            )
        ):
            actual_log = st.session_state.data["logs"][log]

            col_text, col_btn = st.columns([5, 1])

            with col_text:
                st.markdown(f"**📅 {actual_log['date']}** · ⏱ {actual_log.get('minutes', 0)} mins · {actual_log.get('mood', '')}")
                st.markdown(f"{actual_log['text']}")

            with col_btn:
                if st.button("🗑️", key=f"del_{log}_{i}"):
                    st.session_state.data["logs"].pop(log)
                    save_data(st.session_state.data)
                    st.success("Log deleted!")
                    st.rerun()

            st.markdown("---")

# Tab4 : Settings Tab
with tab4:
    st.markdown("### ⚙️ Settings & Goals")
    st.markdown("")
    col1,col2=st.columns(2)

    with col1:
        st.markdown("#### 🎯 Set Your Goals")

        target = st.date_input(
            "Target completion date",
            value=date.today() + timedelta(days=90)
        )

        daily_target = st.slider(
            "Daily study target (minutes)",
            min_value=30,
            max_value=240,
            value=data.get("daily_target_mins", 60),
            step=15
        )

        if st.button("Save Goals"):
            data["target_date"] = target.isoformat()
            data["daily_target_mins"] = daily_target
            save_data(data)
            st.session_state.data = data
            st.success("✅ Goals saved!")
        if data.get("target_date"):
            days_left = (
                date.fromisoformat(data["target_date"]) - date.today()
            ).days
            lecs_left = total - done
            per_day = round(lecs_left / max(1, days_left), 1)

            st.markdown("---")
            st.metric("Days Remaining", max(0, days_left))
            st.metric("Lectures Left", lecs_left)
            st.metric("Needed Per Day", f"{per_day} lectures/day")

    with col2:
        st.markdown("#### 🗃️ Data Management")

        st.markdown("**Export your progress as a backup:**")
        if st.button("📥 Export Progress"):
            st.download_button(
                label="⬇️ Download JSON backup",
                data=json.dumps(data, indent=2),
                file_name="ml_tracker_backup.json",
                mime="application/json"
            )

        st.markdown("---")
        st.markdown("#### 📋 Course Info")
        st.markdown(f"""
| | |
|---|---|
| **Course** | Complete ML, NLP & MLOps Bootcamp |
| **Instructor** | Krish Naik |
| **Platform** | Udemy |
| **Total Sections** | {len(COURSE_SECTIONS)} |
| **Total Lectures** | {TOTAL_LECTURES} |
| **Estimated Hours** | ~99 hours |
        """)

        st.markdown("---")
        st.markdown("**⚠️ Danger Zone**")
        if st.checkbox("I want to reset all my progress"):
            if st.button("🗑️ Reset Everything", type="secondary"):
                if os.path.exists(DATA_FILE):
                    os.remove(DATA_FILE)
                st.session_state.data = load_data()
                st.success("✅ All progress cleared!")
                st.rerun()