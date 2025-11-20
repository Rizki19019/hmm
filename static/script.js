document.addEventListener("DOMContentLoaded", () => {

    // Tombol lari di halaman pertama
    let runButtons = document.querySelectorAll(".run-btn");
    runButtons.forEach(btn => {
        btn.addEventListener("mouseenter", () => {
            btn.style.position = "relative";
            btn.style.left = (Math.random() * 80 - 40) + "px";
            btn.style.top = (Math.random() * 50 - 25) + "px";
        });
    });

    // Tombol kabur di halaman kedua
    let kaburBtn = document.getElementById("kabur-btn");
    if (kaburBtn) {
        kaburBtn.addEventListener("mouseenter", () => {
            kaburBtn.style.position = "relative";
            kaburBtn.style.left = (Math.random() * 140 - 70) + "px";
            kaburBtn.style.top = (Math.random() * 80 - 40) + "px";
        });
    }
});
