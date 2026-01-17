function updateUser(button) {
  let row = button.closest("tr");

  let idCell = row.querySelector(".editable-id");
  let newId = idCell.innerText.replace(/[\n\r]/g, "").trim();

  let nameCell = row.querySelector(".editable");
  let newName = nameCell.innerText.replace(/[\n\r]/g, "").trim();

  if (newId === "" || newName === "") {
    alert("ID and Name cannot be empty!");
    return;
  }

  let form = document.createElement("form");
  form.method = "POST";
  form.action = "/update";

  let oldIdInput = document.createElement("input");
  oldIdInput.type = "hidden";
  oldIdInput.name = "old_id";
  oldIdInput.value = idCell.dataset.oldId;
  form.appendChild(oldIdInput);

  let newIdInput = document.createElement("input");
  newIdInput.type = "hidden";
  newIdInput.name = "new_id";
  newIdInput.value = newId;
  form.appendChild(newIdInput);

  let nameInput = document.createElement("input");
  nameInput.type = "hidden";
  nameInput.name = "name";
  nameInput.value = newName;
  form.appendChild(nameInput);

  document.body.appendChild(form);
  form.submit();
}

// Auto-update on Enter
document.querySelectorAll(".editable, .editable-id").forEach((cell) => {
  cell.addEventListener("keydown", function (e) {
    if (e.key === "Enter") {
      e.preventDefault();
      let row = cell.closest("tr");
      let updateBtn = row.querySelector(".update");
      updateUser(updateBtn);
    }
  });
});
