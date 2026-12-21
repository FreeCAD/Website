/*!
SPDX-License-Identifier: MIT
SPDX-FileCopyrightText: 2026 FreeCAD
SPDX-FileNotice: Part of the Trigo theme for Hugo.
*/

(() => {
  const locale = document.documentElement.lang || undefined;
  const format = new Intl.NumberFormat(locale);

  document.querySelectorAll(".telemetry-list").forEach(section => {
    const table = section.querySelector("table");
    if (!table) return;

    const tools = section.querySelector(".tl-tools");
    const search = tools.querySelector("input");
    const clear = tools.querySelector(".tl-clear");
    const status = section.querySelector(".tl-status");
    const more = section.querySelector(".tl-more");
    const note = section.querySelector(".tl-note");
    const rows = Array.from(table.tBodies[0].rows, row => ({
      row,
      name: (row.dataset.name + " " + row.cells[0].textContent).toLocaleLowerCase(locale),
      missing: Boolean(row.querySelector(".tl-missing"))
    }));
    const increment = Number(section.dataset.limit);
    let limit = increment;
    let matches = rows;

    const update = () => {
      const visible = matches.slice(0, limit);
      const displayed = new Set(visible);
      rows.forEach(entry => { entry.row.hidden = !displayed.has(entry); });
      table.hidden = !visible.length;
      clear.hidden = !search.value;
      more.hidden = visible.length >= matches.length;
      if (note) note.hidden = !visible.some(entry => entry.missing);
      status.textContent = matches.length
        ? section.dataset.status
          .replace("{visible}", format.format(visible.length))
          .replace("{total}", format.format(matches.length))
        : section.dataset.empty;
    };

    const filter = () => {
      const query = search.value.trim().toLocaleLowerCase(locale);
      matches = rows.filter(entry => entry.name.includes(query));
      limit = increment;
      update();
    };
    search.addEventListener("input", filter);
    clear.addEventListener("click", () => {
      search.value = "";
      filter();
      search.focus();
    });
    more.addEventListener("click", event => {
      const firstNew = matches[limit];
      limit += increment;
      update();
      if (event.detail === 0 && firstNew) {
        firstNew.row.tabIndex = -1;
        firstNew.row.focus();
      }
    });

    filter();
    tools.hidden = false;
    status.hidden = false;
  });
})();
