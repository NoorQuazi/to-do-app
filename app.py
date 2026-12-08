
import streamlit as st
import os

TODO_FILE = "todo_list.txt"


def load_tasks():
    if not os.path.exists(TODO_FILE):
        return []

    tasks = []

    with open(TODO_FILE, "r") as f:
        for line in f:
            line = line.strip()

            if line:
                parts = line.split("|", 1)

                if len(parts) == 2:
                    status, task_text = parts
                    tasks.append({
                        "task": task_text,
                        "done": status == "True"
                    })

    return tasks


def save_tasks(tasks):
    with open(TODO_FILE, "w") as f:
        for task in tasks:
            f.write(f"{task['done']}|{task['task']}\n")


# Streamlit Page Configuration
st.set_page_config(
    page_title="Streamlit To-Do App",
    page_icon="📝",
    layout="centered"
)

st.title("📝 Persistent To-Do Application")

# Initialize session state
if "editing_index" not in st.session_state:
    st.session_state.editing_index = None

tasks = load_tasks()

# Add Task Section
st.subheader("Add a New Task")

with st.form(key="add_task_form", clear_on_submit=True):
    new_task = st.text_input(
        "Task description:",
        placeholder="Enter your task here..."
    )

    submit_button = st.form_submit_button(label="Add Task")

    if submit_button and new_task.strip():
        tasks.append({
            "task": new_task.strip(),
            "done": False
        })

        save_tasks(tasks)
        st.success(f"Added task: {new_task}")
        st.rerun()

# Tasks List Section
st.subheader("Your Tasks")

if not tasks:
    st.info("No tasks found. Add a task to get started!")

else:
    for idx, task in enumerate(tasks):

        col_status, col_text, col_edit, col_delete = st.columns(
            [1, 6, 2, 2]
        )

        # Status Checkbox
        with col_status:
            completed = st.checkbox(
                "",
                value=task["done"],
                key=f"check_{idx}"
            )

            if completed != task["done"]:
                tasks[idx]["done"] = completed
                save_tasks(tasks)
                st.rerun()

        # Task Text / Edit Mode
        with col_text:

            if st.session_state.editing_index == idx:

                updated_text = st.text_input(
                    "Edit task:",
                    value=task["task"],
                    key=f"edit_input_{idx}"
                )

                if st.button("Save", key=f"save_btn_{idx}"):

                    if updated_text.strip():
                        tasks[idx]["task"] = updated_text.strip()
                        save_tasks(tasks)

                        st.session_state.editing_index = None
                        st.rerun()

            else:

                if task["done"]:
                    st.markdown(f"~~{task['task']}~~")
                else:
                    st.write(task["task"])

        # Edit Button
        with col_edit:

            if st.session_state.editing_index != idx:

                if st.button("✍️ Edit", key=f"edit_btn_{idx}"):
                    st.session_state.editing_index = idx
                    st.rerun()

            else:

                if st.button("Cancel", key=f"cancel_btn_{idx}"):
                    st.session_state.editing_index = None
                    st.rerun()

        # Delete Button
        with col_delete:

            if st.button("🗑️ Delete", key=f"del_btn_{idx}"):

                deleted_task = tasks.pop(idx)
                save_tasks(tasks)

                st.session_state.editing_index = None

                st.warning(f"Deleted task: {deleted_task['task']}")
                st.rerun()
