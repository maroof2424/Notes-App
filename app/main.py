import streamlit as st
import json
import os

NOTES_FILE = "notes.json"

def load_notes():
    if os.path.exists(NOTES_FILE):
        with open(NOTES_FILE,"r") as f:
            return json.load(f)
    return []

def save_notes(notes):
    with open(NOTES_FILE,"w") as f:
        json.dump(notes,f,indent=4)
st.title("Notes App")

notes = load_notes()

st.sidebar.header("Add a Note")
title = st.sidebar.text_input("Title")
content = st.sidebar.text_area("Content")

if st.sidebar.button("Save Note"):
    if title and content:
        notes.append({"title":title,"content":content})
        save_notes(notes)
        st.sidebar.success("Note saved!")
    else:
        st.sidebar.error("Please enter both title and content")

st.subheader("Your Notes")
if notes:
    for i, note in enumerate(notes):
        with st.expander(note["title"]):
            st.write(note["content"])
        if st.button(f"Delete {note['title']}", key=i):
            notes.pop(i)
            save_notes(notes)
            st.warning("Note deleted")
            st.rerun()


else:
    st.info("no notes found. Add some from the sidebar!")