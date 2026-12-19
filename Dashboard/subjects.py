import streamlit as st
from datetime import timedelta
from deadlines import deadline_fields
from modern_ui import table


def render(tasks, today, refresh):
    if tasks:
        table(
            [
                dict(
                    Subject=t["name"],
                    Type=t["kind"],
                    Due=t["due"],
                    Difficulty=t["difficulty"],
                    Hours=t["hours"],
                    Topics=t["topics"],
                )
                for t in tasks
            ]
        )
    idx = st.selectbox(
        "Add or edit",
        key="taskpick" + str(len(tasks)),
        options=[-1] + list(range(len(tasks))),
        format_func=lambda i: (
            "Add a subject"
            if i < 0
            else f"{tasks[i]['name']} · {tasks[i]['kind']} · {tasks[i]['due']}"
        ),
    )
    item = (
        tasks[idx]
        if idx >= 0
        else dict(
            name="",
            kind="Exam",
            difficulty=3,
            due=(today + timedelta(days=7)).isoformat(),
            hours=4,
            topics="",
        )
    )
    # Hide keyboard hints only on the subject entry form.
    st.html("""
        <style>
        [data-testid="stForm"] [data-testid="InputInstructions"],
        [data-testid="stForm"] [data-testid="stInputInstructions"],
        [data-testid="stForm"] [data-testid="InputInstructions"] span {
            display: none !important;
            visibility: hidden !important;
        }
        </style>
    """)
    with st.form(f"task{idx}", clear_on_submit=idx < 0, enter_to_submit=False):
        a, b = st.columns(2)
        name = a.text_input("Subject name", item["name"], max_chars=55)
        kind, due = deadline_fields(a, b, item, today)
        hours = b.number_input("Remaining study hours", 1, 500, item["hours"])
        diff = st.slider("Difficulty · 1 easy to 5 hard", 1, 5, item["difficulty"])
        topics = st.text_area(
            "Remaining syllabus / topics", item["topics"], max_chars=500
        )
        if st.form_submit_button("Save subject", type="primary"):
            task = dict(
                name=name.strip(),
                kind=kind,
                due=due.isoformat(),
                hours=hours,
                difficulty=diff,
                topics=topics,
            )
            if not name.strip():
                st.error("Enter a subject name.")
            elif any(
                i != idx
                and t["name"].casefold() == task["name"].casefold()
                and t["kind"] == kind
                and t["due"] == task["due"]
                for i, t in enumerate(tasks)
            ):
                st.error("This deadline already exists.")
            else:
                if idx < 0:
                    tasks.append(task)
                else:
                    tasks[idx] = task
                refresh("Subject saved.")
    if idx >= 0 and st.checkbox("Confirm removal", key=f"remove{idx}"):
        if st.button("Delete subject"):
            tasks.pop(idx)
            refresh("Subject deleted.")
