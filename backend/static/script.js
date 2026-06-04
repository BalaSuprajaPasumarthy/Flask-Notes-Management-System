const API_URL = "http://127.0.0.1:5000";

// Add Note
function addNote() {

    const content = document.getElementById("noteInput").value;

    if (content.trim() === "") {
        alert("Please enter a note");
        return;
    }

    fetch(API_URL + "/add_note", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            content: content
        })
    })
    .then(response => response.json())
    .then(data => {
        document.getElementById("noteInput").value = "";
        loadNotes();
    });
}

// Load Notes
function loadNotes() {

    fetch(API_URL + "/get_notes")
    .then(response => response.json())
    .then(notes => {

        document.querySelectorAll("h2")[1].innerHTML =
            `Saved Notes (${notes.length})`;

        const container =
            document.getElementById("notesContainer");

        container.innerHTML = "";

        notes.forEach(note => {

            const div =
                document.createElement("div");

            div.className = "note";

            div.innerHTML = `
                <div class="note-row">

                    <div>

                        <div class="note-text">
                            ${note.content}
                        </div>

                        <small style="color:gray;">
                            ${note.created_at}
                        </small>

                    </div>

                    <div class="action-buttons">

                        <button
                            class="edit-btn"
                            onclick="editNote(${note.id}, '${note.content.replace(/'/g, "\\'")}')">

                            Edit

                        </button>

                        <button
                            class="delete-btn"
                            onclick="deleteNote(${note.id})">

                            Delete

                        </button>

                    </div>

                </div>
            `;

            container.appendChild(div);

        });

    });
}

// Edit Note
function editNote(id, oldContent) {

    const newContent =
        prompt("Edit Note:", oldContent);

    if (
        newContent === null ||
        newContent.trim() === ""
    ) {
        return;
    }

    fetch(API_URL + "/update_note/" + id, {
        method: "PUT",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            content: newContent
        })
    })
    .then(response => response.json())
    .then(data => {
        loadNotes();
    });
}

// Delete Note
function deleteNote(id) {

    if (!confirm("Delete this note?")) {
        return;
    }

    fetch(API_URL + "/delete_note/" + id, {
        method: "DELETE"
    })
    .then(response => response.json())
    .then(data => {
        loadNotes();
    });
}

// Search Notes
function searchNotes() {

    const searchText =
        document.getElementById("searchInput")
        .value
        .toLowerCase();

    const notes =
        document.querySelectorAll(".note");

    notes.forEach(note => {

        const text =
            note.innerText.toLowerCase();

        if (text.includes(searchText)) {
            note.style.display = "block";
        }
        else {
            note.style.display = "none";
        }

    });
}

// Initial Load
loadNotes();