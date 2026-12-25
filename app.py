import os
from pathlib import Path

import streamlit as st # type: ignore


folder = Path("files")
folder.mkdir(exist_ok=True)



def done(message):
    st.session_state.message = message
    st.rerun()


# create file
def create_file():
    name = st.text_input("File name")
    content = st.text_area("Write your content here")

    if st.button("Create"):
        path = folder / Path(name).name  
        if name == "":
            st.warning("Please enter a file name")
        elif path.exists():
            st.error("File name already exists")
        else:
            with open(path, "w") as fs:
                fs.write(content)
            done("Content saved")


# read file
def read_file(path):
    if st.button("Read"):
        with open(path, "r") as fs:
            st.text(fs.read())


# update file
def update_file(path):
    choice = st.radio("Operation", ["Rename", "Append", "Overwrite"])

    if choice == "Rename":
        new_name = st.text_input("New file name")
        if st.button("Rename"):
            new_path = folder / Path(new_name).name
            if new_name == "":
                st.warning("Please enter a file name")
            elif new_path.exists():
                st.error("File already exists")
            else:
                path.rename(new_path)
                done("File renamed")

    elif choice == "Append":
        content = st.text_area("Text to add")
        if st.button("Append"):
            with open(path, "a") as fs:
                fs.write("\n" + content)
            done("Content appended")

    elif choice == "Overwrite":
        content = st.text_area("New content")
        if st.button("Overwrite"):
            with open(path, "w") as fs:
                fs.write(content)
            done("File overwritten")


# delete file
def delete_file(path):
    if st.button("Delete"):
        os.remove(path)
        done("File deleted")


# ---------- main page ----------
st.title("📁 File Manager")

if "message" in st.session_state:
    st.success(st.session_state.pop("message"))

menu = st.selectbox("What do you want to do?", ["Create", "Read", "Update", "Delete"])
files = os.listdir(folder)

try:
    if menu == "Create":
        create_file()
    elif not files:
        st.info("No files yet. Create one first.")
    else:
        path = folder / st.selectbox("Choose a file", files)

        if menu == "Read":
            read_file(path)
        elif menu == "Update":
            update_file(path)
        elif menu == "Delete":
            delete_file(path)
except OSError as err:
    st.error(f"Something went wrong: {err}")