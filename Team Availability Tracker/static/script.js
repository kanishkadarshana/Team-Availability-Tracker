
const membersContainer = document.getElementById("members-container");
const availableCount = document.getElementById("available-count");
const totalCount = document.getElementById("total-count");
const errorMessage = document.getElementById("error-message");

let members = [];

async function loadMembers() {
    try {
        const response = await fetch("/members");

        if (!response.ok) {
            throw new Error("Unable to load team members.");
        }

        members = await response.json();
        renderMembers();

    } catch (error) {
        membersContainer.innerHTML = "<p>Failed to load team members. Please refresh.</p>";
    }
}

function renderMembers() {
    membersContainer.innerHTML = "";

    members.forEach(member => {
        const card = document.createElement("div");

        card.className = `member-card ${member.available ? "available" : "unavailable"}`;

        card.innerHTML = `
            <div class="member-info">
                <h3></h3>
                <p></p>
                <span class="member-status">
                    ${member.available ? "Available" : "Unavailable"}
                </span>
            </div>

            <div class="member-bottom">
                <span>Availability</span>

                <label class="toggle">
                    <input type="checkbox"
                        ${member.available ? "checked" : ""}
                        aria-label="Change availability for ${member.name}">
                    <span class="toggle-slider"></span>
                </label>
            </div>
        `;

        card.querySelector("h3").textContent = member.name;
        card.querySelector(".member-info p").textContent = member.role;

        const toggle = card.querySelector("input");

        toggle.addEventListener("change", () => {
            updateAvailability(member, toggle, card);
        });

        membersContainer.appendChild(card);
    });

    updateCount();
}

function updateCount() {
    const count = members.filter(member => member.available).length;

    availableCount.textContent = count;
    totalCount.textContent = `${members.length} Members`;
}

async function updateAvailability(member, toggle, card) {
    const newStatus = toggle.checked;
    const oldStatus = member.available;

    toggle.disabled = true;
    errorMessage.textContent = "";

    try {
        const response = await fetch(`/members/${member.id}`, {
            method: "PATCH",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                available: newStatus
            })
        });

        if (!response.ok) {
            throw new Error("Could not update availability.");
        }

        const updatedMember = await response.json();

        member.available = updatedMember.available;

        card.classList.toggle("available", member.available);
        card.classList.toggle("unavailable", !member.available);

        card.querySelector(".member-status").textContent =
            member.available ? "Available" : "Unavailable";

        updateCount();

    } catch (error) {
        toggle.checked = oldStatus;
        errorMessage.textContent =
            "Update failed. Please try again.";
    } finally {
        toggle.disabled = false;
    }
}

loadMembers();
