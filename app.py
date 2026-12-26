import time

import streamlit as st

from agents import build_reader_agent, build_search_agent, writer_chain, critic_chain

from datetime import date

st.set_page_config(page_title="Research Desk", page_icon="🔎", layout="centered")


def to_text(output) -> str:
    """Turn a string, message object or list of content blocks into plain text."""
    content = getattr(output, "content", output)
    if isinstance(content, list):
        return "\n".join(
            block.get("text", "") if isinstance(block, dict) else str(block)
            for block in content
        )
    return str(content)


def search(state):
    result = build_search_agent().invoke({
        "messages": [("user", f"Today is {date.today()}. Find recent, reliable and detailed information about: {state['topic']}")]
    })
    return to_text(result["messages"][-1])


def read(state):
    result = build_reader_agent().invoke({
        "messages": [("user",
            f"Based on the following search results about '{state['topic']}', "
            f"pick the most relevant URL and scrape it for deeper content.\n\n"
            f"Search Results:\n{state['search_results'][:800]}"
        )]
    })
    return to_text(result["messages"][-1])


def write(state):
    research = (
        f"SEARCH RESULTS : \n {state['search_results'][:3000]} \n\n"
        f"DETAILED SCRAPED CONTENT : \n {state['scraped_content'][:4000]}"
    )
    return to_text(writer_chain.invoke({"topic": state["topic"], "research": research}))


def critique(state):
    return to_text(critic_chain.invoke({"report": state["report"]}))


# (key in state, label shown to the user, function)
STEPS = [
    ("search_results", "Searching the web", search),
    ("scraped_content", "Reading the top source", read),
    ("report", "Writing the report", write),
    ("feedback", "Reviewing the report", critique),
]


def run_with_retry(step, state, status, label):
    """Run a step; on a rate limit (429), wait for the per-minute quota to reset."""
    for attempt in range(3):
        try:
            return step(state)
        except Exception as error:
            if getattr(error, "status_code", None) != 429 or attempt == 2:
                raise
            status.update(label=f"{label}: rate limit hit, retrying in 60 seconds")
            time.sleep(60)
            status.update(label=label)


def run_pipeline(topic: str) -> dict:
    state = {"topic": topic}
    progress = st.progress(0, text="Starting research")

    for number, (key, label, step) in enumerate(STEPS, start=1):
        with st.status(f"Step {number} of {len(STEPS)}: {label}", expanded=False) as status:
            try:
                state[key] = run_with_retry(step, state, status, label)
            except Exception as error:
                status.update(label=f"{label} failed", state="error", expanded=True)
                st.exception(error)
                break
            st.markdown(state[key])
            status.update(label=f"{label}: done", state="complete")
        progress.progress(number / len(STEPS), text=f"{number} of {len(STEPS)} steps done")

    return state


st.title("🔎 Research Desk")
st.write("Enter a topic. Four agents will search, read, write a report and review it.")

with st.form("research_form"):
    topic = st.text_input("Research topic", placeholder="e.g. Solid-state batteries in 2026")
    submitted = st.form_submit_button("Start research", type="primary")

if submitted:
    if topic.strip():
        st.session_state.pop("result", None)
        st.session_state["result"] = run_pipeline(topic.strip())
    else:
        st.warning("Type a topic first.")

# Results are kept in session_state so they survive reruns (e.g. after a download).
result = st.session_state.get("result")

if result and "report" in result:
    st.divider()
    st.caption(f"Topic: {result['topic']}")

    report_tab, review_tab, sources_tab = st.tabs(["Report", "Critic review", "Research notes"])

    with report_tab:
        st.markdown(result["report"])
        st.download_button(
            "Download report",
            data=result["report"],
            file_name="research_report.md",
            mime="text/markdown",
        )

    with review_tab:
        st.markdown(result.get("feedback", "No review was produced. Run the research again."))

    with sources_tab:
        st.subheader("Search results")
        st.markdown(result["search_results"])
        st.subheader("Scraped content")
        st.markdown(result["scraped_content"])
