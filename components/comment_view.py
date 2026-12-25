import streamlit as st
import re

def render_comment(comment: dict) -> list[dict]:

    st.markdown(f"### ID: `{comment['comment_id']}`")

    st.markdown("**Conversation to be annotated**")

    conversation_formatted = re.sub(
        r"^([A-Z]):",
        r"**\1:**",
        comment["conv"],
        flags=re.MULTILINE
    )

    conversation_formatted = conversation_formatted.replace("$", r"\$")

    st.info(conversation_formatted.replace("\n", "  \n\n"))

    return None
