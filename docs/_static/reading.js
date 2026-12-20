// Sphinx's default message refers to category filters these sites don't have.
Documentation.TRANSLATIONS[
    "Your search did not match any documents. Please make sure that all words are spelled correctly and that you've selected enough categories."
] = "No matches on this site. Check the spelling or try fewer words, such as a class or method name.";

// Use Lumina's toggle to keep the label and pressed state in sync.
document.addEventListener("DOMContentLoaded", () => {
    const touch = matchMedia("(hover: none)").matches;
    const buttons = document.querySelectorAll('.lumina-wrap-toggle[aria-pressed="false"]');
    Array.from(buttons).filter(button => {
        const pre = button.parentElement.querySelector("pre");
        return touch || (pre && pre.scrollWidth > pre.clientWidth);
    }).forEach(button => button.click());
});
