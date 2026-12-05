/*!
SPDX-License-Identifier: MIT
SPDX-FileCopyrightText: 2026 FreeCAD
SPDX-FileNotice: Part of the Trigo theme for Hugo.
*/

(() => {
  const number = new Intl.NumberFormat(document.documentElement.lang || undefined);
  const percent = new Intl.NumberFormat(document.documentElement.lang || undefined, {
    style: "percent", maximumFractionDigits: 1
  });

  function expansion(button, expanded, hasMore) {
    button.hidden = !hasMore;
    button.textContent = expanded ? button.dataset.less : button.dataset.more;
    button.setAttribute("aria-expanded", String(expanded));
  }

  const releases = document.querySelector("#releases.telemetry-comparison");
  const controls = releases?.querySelector("[data-release-controls]");
  if (controls) {
    const limit = Number(releases.dataset.limit);
    const history = JSON.parse(releases.dataset.history);
    const selectors = [...controls.querySelectorAll("[data-snapshot]")];
    const measure = controls.querySelector("[data-measure]");
    const table = releases.querySelector("table");
    const headers = [...table.tHead.rows[0].cells].slice(1);
    const more = releases.querySelector("[data-release-expand]");
    let expanded = false;

    function render() {
      const shares = measure.value === "share";
      const snapshots = selectors.map((select, i) => {
        const selected = select.selectedOptions[0];
        for (const option of select.options) option.disabled = option.value === selectors[1 - i].value;
        headers[i].querySelector("span").textContent = selected.text;
        headers[i].querySelector("small").textContent = selected.dataset.coverage;
        return {versions: history[selected.value].versions, total: Number(selected.dataset.total)};
      });
      const versions = [...new Set(snapshots.flatMap(s => Object.keys(s.versions)))];
      const peak = name => Math.max(...snapshots.map(s => s.versions[name] ?? 0));
      versions.sort((a, b) => peak(b) - peak(a) || a.localeCompare(b));
      const countScale = Math.max(1, ...snapshots.map(s => s.total));
      const rows = document.createDocumentFragment();
      for (const version of expanded ? versions : versions.slice(0, limit)) {
        const row = document.createElement("tr");
        const heading = document.createElement("th");
        heading.scope = "row";
        heading.textContent = version;
        row.append(heading);
        for (const snapshot of snapshots) {
          const count = snapshot.versions[version] ?? 0;
          const share = snapshot.total ? count / snapshot.total : 0;
          const cell = row.insertCell();
          const value = document.createElement("span");
          value.textContent = shares ? (snapshot.total ? percent.format(share) : "—") : number.format(count);
          const bar = document.createElement("i");
          bar.setAttribute("aria-hidden", "true");
          bar.style.setProperty("--fill", 100 * (shares ? share : count / countScale) + "%");
          cell.append(value, bar);
        }
        rows.append(row);
      }
      table.tBodies[0].replaceChildren(rows);
      expansion(more, expanded, versions.length > limit);
    }
    controls.addEventListener("change", render);
    more.addEventListener("click", () => { expanded = !expanded; render(); });
    render();
    controls.hidden = false;
  }

  const screens = document.querySelector("#screens.telemetry-comparison");
  if (screens) {
    const limit = Number(screens.dataset.limit);
    const result = screens.querySelector("[data-fit-result]");
    for (const item of screens.querySelectorAll("[data-fit]")) {
      const button = document.createElement("button");
      button.type = "button";
      button.textContent = item.textContent;
      button.setAttribute("aria-label", item.dataset.fit);
      button.setAttribute("aria-pressed", "false");
      button.addEventListener("click", () => {
        screens.querySelector('.telemetry-fit-table [aria-pressed="true"]')?.setAttribute("aria-pressed", "false");
        button.setAttribute("aria-pressed", "true");
        result.textContent = item.dataset.fit;
      });
      item.replaceWith(button);
    }

    const select = screens.querySelector("select[data-width]");
    const groups = [...screens.querySelectorAll("details[data-width]")];
    const more = screens.querySelector("[data-width-expand]");
    let expanded = false;
    function filterWidths() {
      const width = select.value;
      groups.forEach((group, index) => {
        group.hidden = width ? group.dataset.width !== width : !expanded && index >= limit;
        if (width && !group.hidden) group.open = true;
      });
      expansion(more, expanded, !width && groups.length > limit);
    }
    select.addEventListener("change", filterWidths);
    more.addEventListener("click", () => { expanded = !expanded; filterWidths(); });
    filterWidths();
    select.parentElement.hidden = false;
  }
})();
