(() => {
  "use strict";

  const names = new Intl.Collator("en", { numeric: true, sensitivity: "base" });
  const numbers = new Intl.NumberFormat("en");
  const shares = new Intl.NumberFormat("en", {
    style: "percent",
    minimumFractionDigits: 1,
    maximumFractionDigits: 1
  });

  function node(tag, className, text) {
    const element = document.createElement(tag);
    if (className) element.className = className;
    if (text !== undefined) element.textContent = text;
    return element;
  }

  function countLabel(kind) {
    const label = node("span", "tl-count-label");
    const marker = node("i", "tl-key tl-" + kind);
    marker.setAttribute("aria-hidden", "true");
    label.append(marker, kind === "enabled" ? "Enabled" : "Disabled");
    return label;
  }

  function nameCell(name) {
    const cell = node("th", "tl-name", name);
    cell.scope = "row";
    return cell;
  }

  function browser(container, settings) {
    const wrap = node("div", "telemetry-list tl-" + settings.kind);
    const toolbar = node("div", "tl-toolbar");
    const label = node("label", "tl-label");
    label.append(node("span", "", settings.searchLabel));
    const input = node("input", "tl-search");
    input.type = "search";
    input.placeholder = settings.placeholder;
    input.autocomplete = "off";
    label.append(input);
    const clear = node("button", "tl-button tl-clear", "Clear search");
    clear.type = "button";
    clear.hidden = true;
    toolbar.append(label, clear);
    const intro = node("p", "tl-intro", settings.intro);
    const status = node("p", "tl-status");
    status.setAttribute("role", "status");
    status.setAttribute("aria-atomic", "true");
    const table = node("table", "tl-table");
    const caption = node("caption", "tl-visually-hidden", settings.caption);
    const head = table.createTHead().insertRow();
    for (const col of settings.columns) {
      const th = node("th", col.className);
      th.scope = "col";
      th.append(col.label);
      head.append(th);
    }
    const body = table.createTBody();
    table.prepend(caption);
    const missing = node("p", "tl-note", "A dash means the workbench has no entry in that list.");
    const more = node("button", "tl-button tl-more");
    more.type = "button";
    wrap.append(intro, toolbar, status, table, missing, more);
    container.replaceChildren(wrap);
    let query = "";
    let limit = settings.initialCount;
    let matches = settings.initial;

    function paint() {
      const visible = matches.slice(0, limit);
      body.replaceChildren(...visible.map(settings.row));
      table.hidden = !visible.length;
      clear.hidden = !input.value;
      missing.hidden = !settings.showMissing || !visible.some(settings.showMissing);
      more.hidden = visible.length >= matches.length;
      more.textContent = query ? "Show more matches" : "Show more " + settings.plural;
      if (!matches.length) {
        status.textContent = "No " + settings.plural + " match your search.";
      } else if (query) {
        status.textContent = "Showing " + visible.length + " of " + matches.length +
          (matches.length === 1 ? " match" : " matches");
      } else {
        status.textContent = "Showing " + visible.length + " of " + matches.length + " " + settings.plural;
      }
    }

    function search() {
      query = input.value.trim().toLowerCase();
      matches = query
        ? settings.ordered.filter(entry => entry.name.toLowerCase().includes(query))
        : settings.initial;
      limit = query ? settings.increment : settings.initialCount;
      paint();
    }
    input.addEventListener("input", search);
    clear.addEventListener("click", () => {
      input.value = "";
      search();
      input.focus();
    });
    more.addEventListener("click", event => {
      const previous = Math.min(limit, matches.length);
      limit += settings.increment;
      paint();
      if (event.detail === 0 && body.rows[previous]) {
        body.rows[previous].tabIndex = -1;
        body.rows[previous].focus();
      }
    });
    paint();
  }

  function mark(count, maximum, kind) {
    const element = node("i", "tl-dot tl-" + kind);
    element.style.left = 100 * count / maximum + "%";
    return element;
  }

  function workbenchRow(entry, maximum) {
    const row = node("tr");
    row.append(nameCell(entry.name));
    const chartCell = node("td", "tl-chart");
    const chart = node("div", "tl-track");
    chart.setAttribute("aria-hidden", "true");
    const { enabled, disabled } = entry;
    if (enabled !== null && disabled !== null) {
      const line = node("span", "tl-connector");
      line.style.left = 100 * Math.min(enabled, disabled) / maximum + "%";
      line.style.width = 100 * Math.abs(enabled - disabled) / maximum + "%";
      chart.append(line);
      if (enabled === disabled) chart.classList.add("tl-tied");
    }
    if (enabled !== null) chart.append(mark(enabled, maximum, "enabled"));
    if (disabled !== null) chart.append(mark(disabled, maximum, "disabled"));
    chartCell.append(chart);
    row.append(chartCell);
    for (const value of [enabled, disabled]) {
      const cell = node("td", "tl-number");
      if (value === null) {
        const dash = node("span", "", "—");
        dash.setAttribute("aria-hidden", "true");
        cell.append(dash, node("span", "tl-visually-hidden", "No entry"));
      } else {
        cell.textContent = numbers.format(value);
      }
      row.append(cell);
    }
    return row;
  }

  window.renderWorkbenches = (container, data) => {
    const enabled = data.workbench_enabled_list;
    const disabled = data.workbench_disabled_list;
    const all = new Set([...Object.keys(enabled), ...Object.keys(disabled)]);
    all.delete("None");
    const ordered = Array.from(all, name => ({
      name, enabled: enabled[name] ?? null, disabled: disabled[name] ?? null
    })).sort((a, b) => names.compare(a.name, b.name));
    const featured = ["Sketcher", "BIM", "CAM", "OpenSCAD", "Robot"];
    const initial = [
      ...featured.map(name => ordered.find(entry => entry.name === name)).filter(Boolean),
      ...ordered.filter(entry => !featured.includes(entry.name))
    ];
    const largest = ordered.reduce((n, entry) => Math.max(n, entry.enabled ?? 0, entry.disabled ?? 0), 0);
    const maximum = Math.max(100, Math.ceil(largest / 100) * 100);
    const axis = node("span", "tl-axis");
    axis.append(node("span", "", "0"), node("span", "", numbers.format(maximum) + " reports"));
    browser(container, {
      kind: "workbenches", plural: "workbenches", searchLabel: "Find a workbench",
      placeholder: "Search by workbench name", caption: "Workbench counts in reported configuration lists",
      intro: "Counts show how many reports list each workbench as enabled or disabled.",
      initial, ordered, initialCount: 5, increment: 10, row: entry => workbenchRow(entry, maximum),
      showMissing: entry => entry.enabled === null || entry.disabled === null,
      columns: [
        { className: "tl-name", label: "Workbench" },
        { className: "tl-chart", label: axis },
        { className: "tl-number", label: countLabel("enabled") },
        { className: "tl-number", label: countLabel("disabled") }
      ]
    });
  };

  window.renderAddons = (container, data) => {
    const total = data.total_users;
    const ordered = Object.entries(data.mods)
      .map(([name, count]) => ({ name, count }))
      .sort((a, b) => b.count - a.count || names.compare(a.name, b.name));
    browser(container, {
      kind: "addons", plural: "add-ons", searchLabel: "Find an add-on",
      placeholder: "Search by add-on name", caption: "Installed add-ons reported by participants",
      intro: "Shares use all " + numbers.format(total) +
        " telemetry participants. A participant can report several installed add-ons.",
      ordered, initial: ordered, initialCount: 10, increment: 10,
      columns: [
        { className: "tl-name", label: "Add-on" },
        { className: "tl-number", label: "Participants" },
        { className: "tl-number", label: "Share" }
      ],
      row: entry => {
        const row = node("tr");
        const percent = total > 0 ? shares.format(entry.count / total) : "—";
        row.append(nameCell(entry.name), node("td", "tl-number", numbers.format(entry.count)),
          node("td", "tl-number", percent));
        return row;
      }
    });
  };
})();
