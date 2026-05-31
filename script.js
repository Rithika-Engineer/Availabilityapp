const usersList = document.getElementById("usersList");

async function loadUsers() {
  try {
    const response = await fetch("http://127.0.0.1:5000/users");
    const users = await response.json();

    usersList.innerHTML = "";

    users.forEach((user) => {
      const card = document.createElement("div");
      card.className = "user-card";

      const info = document.createElement("div");
      info.className = "user-info";

      const name = document.createElement("h3");
      name.innerText = user.name;

      const status = document.createElement("span");
      status.className = user.available ? "status available" : "status unavailable";
      status.innerText = user.available ? "Available ✅" : "Unavailable ❌";

      info.appendChild(name);
      info.appendChild(status);

      const toggleBox = document.createElement("div");
      toggleBox.className = "toggle-box";

      const label = document.createElement("label");
      label.innerText = "Toggle";

      const toggle = document.createElement("input");
      toggle.type = "checkbox";
      toggle.className = "switch";
      toggle.checked = user.available;

      toggle.addEventListener("change", async () => {
        try {
          const response = await fetch(`http://127.0.0.1:5000/users/${user.id}/toggle`, {
            method: "PUT",
            headers: {
              "Content-Type": "application/json"
            },
            body: JSON.stringify({
              available: toggle.checked
            })
          });

          if (!response.ok) {
            alert("Could not update availability");
            toggle.checked = !toggle.checked;
            return;
          }

          loadUsers();
        } catch (error) {
          console.log("Toggle error:", error);
          alert("Error updating availability");
          toggle.checked = !toggle.checked;
        }
      });

      toggleBox.appendChild(label);
      toggleBox.appendChild(toggle);

      card.appendChild(info);
      card.appendChild(toggleBox);

      usersList.appendChild(card);
    });
  } catch (error) {
    console.log("Load users error:", error);
  }
}

loadUsers();