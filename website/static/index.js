/**
 * Deletes a note by its ID using a POST request.
 * On success, reloads the home page.
 * Handles errors gracefully.
 * @param {number} noteId - The ID of the note to delete.
 */
function deleteNote(noteId) {
  // Validate noteId
  if (!noteId) {
    alert("Invalid note ID.");
    return;
  }
  // Backend expects JSON payload: { "noteId": <int> } and deletes the note
  // only if it belongs to the currently authenticated user.
  fetch("/delete-note", {
    method: "POST",
    headers: {
      "Content-Type": "application/json"
    },
    body: JSON.stringify({ noteId: noteId }),
  })
    .then((res) => {
      if (!res.ok) {
        // Non-2xx responses still resolve the promise; treat them as errors.
        throw new Error("Failed to delete note.");
      }
      // Redirect to home page after deletion
      window.location.href = "/";
    })
    .catch((err) => {
      // Basic UI feedback for network/server errors.
      alert("Error deleting note: " + err.message);
    });
}
