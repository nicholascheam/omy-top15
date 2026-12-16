document.addEventListener("DOMContentLoaded", function() {
    // Add toggle button to header
    const nav = document.querySelector("nav");
    if (nav) {
        // Check what the inline script in <head> decided
        const isCurrentlyDark = document.documentElement.getAttribute("data-theme") === "dark";

        const toggleBtn = document.createElement("a");
        toggleBtn.href = "#";
        toggleBtn.style.marginLeft = "15px";
        toggleBtn.style.fontSize = "1.2em";
        
        // Set the initial icon based on the current theme
        toggleBtn.innerText = isCurrentlyDark ? "☀️" : "🌙";

        toggleBtn.addEventListener("click", function(e) {
            e.preventDefault();
            const isDark = document.documentElement.getAttribute("data-theme") === "dark";

            if (isDark) {
                document.documentElement.removeAttribute("data-theme");
                localStorage.setItem("theme", "light");
                toggleBtn.innerText = "🌙";
            } else {
                document.documentElement.setAttribute("data-theme", "dark");
                localStorage.setItem("theme", "dark");
                toggleBtn.innerText = "☀️";
            }
        });
        nav.appendChild(toggleBtn);
    }
});
