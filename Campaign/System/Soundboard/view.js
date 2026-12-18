const vault = dv.app.vault;
const file = vault.getAbstractFileByPath(input.file);
if (!file) {
    dv.paragraph("Missing sound cue: " + input.file);
    return;
}

const row = dv.container.createDiv();
row.style.cssText = "display:flex;align-items:center;gap:12px;flex-wrap:wrap;padding:4px 0";
const button = row.createEl("button", { text: "▶  " + input.label, cls: "mod-cta" });
button.type = "button";
button.style.cssText = "min-width:145px;min-height:40px;font-weight:700;font-size:16px";
const slider = row.createEl("input", {
    attr: { type: "range", min: "0", max: "100", "aria-label": input.label + " volume" }
});
slider.style.width = "120px";
const level = row.createEl("span");
level.style.fontVariantNumeric = "tabular-nums";
const player = row.createEl("audio");
player.preload = "auto";
player.hidden = true;

// Keep a sound check valid when Dataview refreshes during the session.
const key = "cue-volume:" + vault.getName() + ":" + file.path;
slider.value = sessionStorage.getItem(key) ?? "60";
function setVolume() {
    player.volume = Number(slider.value) / 100;
    level.textContent = slider.value + "%";
}
setVolume();
slider.oninput = () => {
    setVolume();
    sessionStorage.setItem(key, slider.value);
};

const reset = () => { button.textContent = "▶  " + input.label; };
player.onended = reset;
player.onpause = reset;
player.onplaying = () => { button.textContent = "■  Stop"; };
player.onerror = () => {
    button.disabled = true;
    button.textContent = "Open audio file";
    dv.paragraph(dv.fileLink(input.file));
};
player.src = vault.getResourcePath(file);
button.onclick = () => {
    if (!player.paused) {
        player.pause();
        return;
    }
    player.currentTime = 0;
    player.play().catch(() => { button.textContent = "▶  Retry " + input.label; });
};
