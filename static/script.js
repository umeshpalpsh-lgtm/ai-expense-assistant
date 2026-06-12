const revealItems = document.querySelectorAll(".reveal");
const observer = new IntersectionObserver(
    (entries) => {
        entries.forEach((entry) => {
            if (entry.isIntersecting) {
                entry.target.classList.add("visible");
                observer.unobserve(entry.target);
            }
        });
    },
    { threshold: 0.14 }
);
revealItems.forEach((item) => observer.observe(item));

const form = document.getElementById("inquiry-form");
const statusEl = document.getElementById("form-status");
const interestSelect = form?.querySelector("select[name='interest']");

document.querySelectorAll(".inquiry-trigger").forEach((button) => {
    button.addEventListener("click", () => {
        const interest = button.dataset.interest;
        if (interestSelect && interest) {
            const matchingOption = Array.from(interestSelect.options).find((option) =>
                interest.toLowerCase().includes(option.value.toLowerCase().slice(0, 7)) ||
                option.value.toLowerCase().includes(interest.toLowerCase().slice(0, 7))
            );
            if (matchingOption) interestSelect.value = matchingOption.value;
        }
        document.querySelector(".inquiry-section")?.scrollIntoView({ behavior: "smooth" });
    });
});

form?.addEventListener("submit", async (event) => {
    event.preventDefault();
    statusEl.textContent = "Sending inquiry...";
    statusEl.className = "";

    const payload = Object.fromEntries(new FormData(form).entries());

    try {
        const response = await fetch("/api/inquiry", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify(payload),
        });
        const data = await response.json();

        if (!response.ok || !data.ok) {
            throw new Error(data.error || "Inquiry submit nahi ho payi.");
        }

        statusEl.textContent = data.message;
        statusEl.className = "success";
        form.reset();
    } catch (error) {
        statusEl.textContent = error.message || "Server error. Dobara try karo.";
        statusEl.className = "error";
    }
});
