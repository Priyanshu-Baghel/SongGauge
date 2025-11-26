document.addEventListener("DOMContentLoaded", () => {
  const form = document.getElementById("contactForm");
  const status = document.getElementById("status");
  const entriesDiv = document.getElementById("entries");

  form.addEventListener("submit", async (e) => {
    e.preventDefault();
    status.textContent = "Sending...";
    const data = {
      name: form.name.value,
      email: form.email.value,
      message: form.message.value
    };

    try {
      const res = await fetch("/api/submit", {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify(data)
      });
      const json = await res.json();
      if (res.ok) {
        status.textContent = "Sent! Thank you.";
        // Prepend new entry to list
        const item = document.createElement("div");
        item.className = "p-3 rounded-lg border";
        item.innerHTML = `<div class="text-sm font-semibold">${data.name}</div>
                          <div class="text-xs text-gray-500">${data.email}</div>
                          <div class="mt-1 text-sm">${data.message}</div>`;
        entriesDiv.prepend(item);

        form.reset();
      } else {
        status.textContent = json.error || "Error sending.";
      }
    } catch (err) {
      console.error(err);
      status.textContent = "Network error.";
    }

    setTimeout(() => {
      status.textContent = "";
    }, 3500);
  });
});
