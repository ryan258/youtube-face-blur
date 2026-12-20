"use strict";

const enable = document.getElementById("enable");
const status = document.getElementById("status");
const pause = document.getElementById("pause");

function showEnabled(moveFocus = false) {
  enable.hidden = true;
  pause.hidden = false;
  status.textContent = "Face blur is enabled. Refresh any open YouTube tabs.";
  if (moveFocus) status.focus();
}

async function readChoice() {
  try {
    const { faceBlurEnabled } = await chrome.storage.local.get("faceBlurEnabled");
    if (faceBlurEnabled === true) {
      showEnabled();
    } else {
      status.textContent = "Face blur is off.";
      enable.disabled = false;
    }
  } catch {
    status.textContent = "Couldn’t read your choice. Close and reopen this popup to try again.";
  }
}

enable.addEventListener("click", async () => {
  enable.disabled = true;
  status.textContent = "Saving your choice…";
  try {
    await chrome.storage.local.set({ faceBlurEnabled: true });
    showEnabled(true);
  } catch {
    status.textContent = "Couldn’t save your choice. Try again.";
    enable.disabled = false;
    enable.focus();
  }
});

readChoice();
