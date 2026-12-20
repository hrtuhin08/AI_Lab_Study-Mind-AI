"""Personal profile, optional photo and education information."""

from datetime import date
from io import BytesIO
from PIL import Image, ImageOps
import streamlit as st
import database as db
import json


def prepare_picture(raw):
    if len(raw) > 5 * 1024 * 1024:
        raise ValueError("Choose a picture up to 5 MB.")
    try:
        with Image.open(BytesIO(raw), formats=["JPEG", "PNG"]) as source:
            if source.width * source.height > 24000000:
                raise ValueError("Choose a smaller image.")
            photo = ImageOps.exif_transpose(source).convert("RGB")
            photo = ImageOps.fit(photo, (384, 384), method=Image.Resampling.LANCZOS)
            output = BytesIO()
            photo.save(output, "JPEG", quality=90, exif=b"")
            return output.getvalue()
    except (OSError, ValueError, SyntaxError, Image.DecompressionBombError) as exc:
        raise ValueError(
            "Choose a valid JPG or PNG image up to 24 megapixels."
        ) from exc


def get_profile(uid):
    with db.connection() as con:
        con.execute("""CREATE TABLE IF NOT EXISTS profiles(
             owner INTEGER PRIMARY KEY REFERENCES students(id),
             details TEXT NOT NULL, picture BLOB)""")
        row = con.execute(
            "SELECT details, picture FROM profiles WHERE owner=?", (uid,)
        ).fetchone()
    return (json.loads(row["details"]), row["picture"]) if row else ({}, None)


def update_profile(uid, version, name, details, picture):
    # Keep personal details out of the planner inputs and routine history.
    with db.connection() as con:
        if not con.execute(
            "UPDATE students SET name=? WHERE id=? AND version=?", (name, uid, version)
        ).rowcount:
            raise ValueError("Session expired. Please log in again.")
        con.execute(
            """INSERT INTO profiles(owner, details, picture) VALUES(?,?,?)
                       ON CONFLICT(owner) DO UPDATE SET details=excluded.details,
                       picture=excluded.picture""",
            (uid, json.dumps(details), picture),
        )


def render(user, refresh):
    # Keep the two-argument interface used by the original app.
    uid, version = st.session_state.user
    details, picture = get_profile(uid)

    left, right = st.columns([1, 4])
    if picture:
        left.image(picture, width=128)
    else:
        left.info("No photo yet")
    right.subheader("Student account")
    right.text(user["name"])
    right.text(user["email"])
    right.caption("Only your name is required. Your email is used for login.")

    with st.form("profile", clear_on_submit=False):
        st.subheader("Personal information")
        a, b = st.columns(2)
        name = a.text_input("Full name", user["name"], max_chars=70)
        dob = b.date_input(
            "Date of birth",
            value=date.fromisoformat(details["dob"]) if details.get("dob") else None,
            min_value=date(1900, 1, 1),
            max_value=date.today(),
            format="DD/MM/YYYY",
        )
        upload = st.file_uploader(
            "Profile picture",
            type=["jpg", "jpeg", "png"],
            max_upload_size=5,
            key=f"photo_{uid}_{st.session_state.get('photo_revision',0)}",
            help="JPG or PNG, up to 5 MB. The center is cropped to a square.",
        )
        remove = picture is not None and st.checkbox("Remove current picture")
        st.subheader("Education information")
        a, b = st.columns(2)
        fields = {}
        for column, field, label, example in [
            (
                a,
                "institution",
                "School, college or university",
                "United International University",
            ),
            (b, "level", "Education level", "Undergraduate"),
            (
                a,
                "department",
                "Department or major",
                "Computer Science and Engineering",
            ),
            (b, "degree", "Degree or program", "BSc in CSE"),
            (a, "term", "Class, year or semester", "Semester 5"),
            (b, "student_id", "Student ID", "Optional"),
        ]:
            fields[field] = column.text_input(
                label, details.get(field, ""), placeholder=example, max_chars=120
            ).strip()
        if st.form_submit_button("Update profile", type="primary"):
            if not name.strip():
                st.error("Enter your name.")
                return
            if upload and remove:
                st.error("Choose either a replacement or removal.")
                return
            fields["dob"] = dob.isoformat() if dob else None
            try:
                if upload:
                    picture = prepare_picture(upload.getvalue())
                update_profile(
                    uid, version, name.strip(), fields, None if remove else picture
                )
            except ValueError as exc:
                st.error(str(exc))
                return
            st.session_state.photo_revision = (
                st.session_state.get("photo_revision", 0) + 1
            )
            st.session_state.flash = "Profile updated."
            st.rerun()
