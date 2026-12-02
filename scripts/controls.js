// Obsidian-style graph settings panel, shared by the 2D and 3D pages.
// groups: [[title, items, openByDefault], ...]
// item:   {key, label, min, max, step, value}  -> slider
//         {key, label, type: "toggle", value}  -> checkbox
// apply(changedKey, state) is called on every change (and once with key=null at start).
function makeControls(storageKey, groups, apply) {
  let saved = {};
  try { saved = JSON.parse(localStorage.getItem(storageKey) || "{}"); } catch (_) {}
  const state = {};
  const host = document.getElementById("controls");
  const save = () => { try { localStorage.setItem(storageKey, JSON.stringify(state)); } catch (_) {} };

  for (const [title, items, open] of groups) {
    const det = document.createElement("details");
    det.open = !!open && !matchMedia("(max-width: 760px)").matches;   // keep phones uncluttered
    det.innerHTML = `<summary>${title}</summary>`;
    for (const it of items) {
      state[it.key] = saved[it.key] ?? it.value;
      const div = document.createElement("div");
      div.className = "ctl";
      if (it.type === "toggle") {
        div.innerHTML = `<label class="tog"><input type="checkbox"${state[it.key] ? " checked" : ""}> ${it.label}</label>`;
        div.querySelector("input").addEventListener("change", e => {
          state[it.key] = e.target.checked; save(); apply(it.key, state);
        });
      } else {
        div.innerHTML = `<div class="row"><span>${it.label}</span><span class="val"></span></div>
          <input type="range" min="${it.min}" max="${it.max}" step="${it.step}" value="${state[it.key]}">`;
        const val = div.querySelector(".val");
        const show = () => { val.textContent = (+state[it.key]).toFixed(it.step < 1 ? 2 : 0); };
        show();
        div.querySelector("input").addEventListener("input", e => {
          state[it.key] = +e.target.value; show(); save(); apply(it.key, state);
        });
      }
      det.appendChild(div);
    }
    host.appendChild(det);
  }
  const reset = document.createElement("button");
  reset.className = "reset";
  reset.textContent = "Reset to defaults";
  reset.addEventListener("click", () => { try { localStorage.removeItem(storageKey); } catch (_) {} location.reload(); });
  host.appendChild(reset);

  apply(null, state);
  return state;
}
