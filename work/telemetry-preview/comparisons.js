(() => {
  "use strict";

  const number = new Intl.NumberFormat("en");
  const percentage = new Intl.NumberFormat("en", {style: "percent", maximumFractionDigits: 1});
  const shortDate = new Intl.DateTimeFormat("en-GB", {day: "numeric", month: "short", timeZone: "UTC"});
  const fullDate = new Intl.DateTimeFormat("en-GB", {day: "numeric", month: "short", year: "numeric", timeZone: "UTC"});
  const formatDate = (date, formatter = shortDate) => formatter.format(new Date(date + "T00:00:00Z"));
  const total = values => values.reduce((sum, value) => sum + value, 0);

  function element(tag, className, text) {
    const node = document.createElement(tag);
    if (className) node.className = className;
    if (text !== undefined) node.textContent = text;
    return node;
  }

  function button(caption, className, action) {
    const node = element("button", className, caption);
    node.type = "button";
    node.addEventListener("click", action);
    return node;
  }

  function selector(label, options, value) {
    const field = element("label", "fc-cmp-field", label);
    const select = element("select");
    for (const [key, text] of options) select.add(new Option(text, key));
    select.value = value;
    field.append(select);
    return {field, select};
  }

  function labeledGroup(label, className) {
    const group = element("div", className);
    group.setAttribute("role", "group");
    group.setAttribute("aria-label", label);
    return group;
  }

  function mark(value, maximum, series) {
    const track = element("span", "fc-cmp-track");
    track.setAttribute("aria-hidden", "true");
    const fill = element("span", "fc-cmp-bar fc-cmp-" + series);
    fill.style.width = (maximum > 0 ? 100 * value / maximum : 0) + "%";
    track.append(fill);
    return track;
  }

  window.renderReleases = function renderReleases(container, data, history) {
    const dates = Object.keys(history).sort();
    const root = element("div", "fc-cmp");
    container.replaceChildren(root);
    if (dates.length < 2) {
      root.textContent = "A second dated snapshot is needed for comparison.";
      return;
    }
    const latest = dates.at(-1);
    const options = dates.map(date => [date, formatDate(date, fullDate)]);
    const first = selector("First snapshot", options, dates.includes("2026-11-09") && latest !== "2026-11-09" ? "2026-11-09" : dates.at(-2));
    const second = selector("Second snapshot", options, latest);
    const controls = element("div", "fc-cmp-controls");
    const measure = labeledGroup("Measure", "fc-cmp-toggle");
    let mode = "share";
    let expanded = false;
    const modes = [["share", "Share"], ["count", "Report count"]].map(([id, label]) => {
      const control = button(label, "", () => { mode = id; update(); });
      measure.append(control);
      return [id, control];
    });
    const coverage = element("p", "fc-cmp-note");
    coverage.setAttribute("aria-live", "polite");
    const chart = element("div", "fc-cmp-chart");
    const more = button("", "fc-cmp-link", () => { expanded = !expanded; update(); });
    const maxima = {count: 0, share: 0};
    for (const {versions} of Object.values(history)) {
      const values = Object.values(versions);
      if (!values.length) continue;
      const peak = Math.max(...values);
      maxima.count = Math.max(maxima.count, peak);
      maxima.share = Math.max(maxima.share, peak / (total(values) || 1));
    }
    const domains = {count: Math.max(50, Math.ceil(maxima.count / 50) * 50), share: Math.max(0.1, Math.ceil(maxima.share * 10) / 10)};

    function update() {
      for (const option of first.select.options) option.disabled = option.value === second.select.value;
      for (const option of second.select.options) option.disabled = option.value === first.select.value;
      for (const [id, control] of modes) control.setAttribute("aria-pressed", String(mode === id));
      const snapshots = [first.select.value, second.select.value].map(date => {
        const source = history[date];
        return {date, versions: source.versions, reports: total(Object.values(source.versions)), users: source.users};
      });
      coverage.textContent = snapshots.map(s => formatDate(s.date) + " · " + number.format(s.reports) + " version reports from " + number.format(s.users) + " participants").join("  /  ");
      const versions = [...new Set(snapshots.flatMap(s => Object.keys(s.versions)))];
      const peak = version => Math.max(...snapshots.map(s => s.versions[version] ?? 0));
      versions.sort((a,b) => peak(b) - peak(a) || a.localeCompare(b, "en", {numeric: true}));
      const format = mode === "share" ? n => percentage.format(n) : n => number.format(n);
      const table = element("table", "fc-cmp-release");
      table.setAttribute("aria-label", mode === "share" ? "Share of all version reports in each snapshot" : "Version reports in each snapshot");
      const head = table.createTHead().insertRow();
      const headers = ["Release", "0–" + format(domains[mode]) + (mode === "count" ? " reports" : ""), ...snapshots.map(s => formatDate(s.date))];
      headers.forEach((caption, index) => {
        const cell = element("th", index < 2 ? "" : "fc-cmp-numeric");
        cell.scope = "col";
        if (index > 1) cell.append(element("i", "fc-cmp-swatch fc-cmp-" + (index === 2 ? "first" : "second")));
        cell.append(document.createTextNode(caption));
        head.append(cell);
      });
      const body = table.createTBody();
      for (const version of expanded ? versions : versions.slice(0, 5)) {
        const row = body.insertRow();
        const name = element("th", "", version);
        name.scope = "row";
        row.append(name);
        const bars = row.insertCell();
        const stack = element("span", "fc-cmp-bars");
        bars.append(stack);
        snapshots.forEach((s, index) => {
          const count = s.versions[version] ?? 0;
          const value = mode === "share" ? (s.reports ? count/s.reports : 0) : count;
          stack.append(mark(value, domains[mode], index ? "second" : "first"));
          const cell = row.insertCell();
          cell.className = "fc-cmp-numeric";
          cell.textContent = mode === "share" && !s.reports ? "—" : format(value);
        });
      }
      chart.replaceChildren(table);
      more.hidden = versions.length <= 5;
      more.textContent = expanded ? "Show top 5 releases" : "Show all " + versions.length + " releases";
      more.setAttribute("aria-expanded", String(expanded));
    }

    first.select.addEventListener("change", update);
    second.select.addEventListener("change", update);
    controls.append(first.field, second.field, measure);
    root.append(controls, coverage, chart, more);
    update();
  };

  window.renderScreens = function renderScreens(container, data) {
    const pairs = Object.entries(data.screen_resolution).flatMap(([label, count]) => {
      const match = /^(\d+)\s*[x×]\s*(\d+)$/.exec(label);
      return match ? [{width: Number(match[1]), height: Number(match[2]), count}] : [];
    });
    const reports = total(pairs.map(p => p.count));
    const root = element("div", "fc-cmp fc-cmp-screens");
    container.replaceChildren(root);
    if (!reports) {
      root.textContent = "No screen sizes were reported.";
      return;
    }
    const countWidths = new Map();
    for (const {width, count} of pairs) countWidths.set(width, (countWidths.get(width) ?? 0) + count);
    const ranked = [...countWidths].sort((a,b) => b[1]-a[1] || a[0]-b[0]);
    const views = labeledGroup("Screen size view", "fc-cmp-toggle");
    const fit = element("div", "fc-cmp-fit");
    const widths = element("div", "fc-cmp-widths");
    function view(showFit) {
      fit.hidden = !showFit;
      widths.hidden = showFit;
      fitButton.setAttribute("aria-pressed", String(showFit));
      widthsButton.setAttribute("aria-pressed", String(!showFit));
    }
    const fitButton = button("Layout coverage", "", () => view(true));
    const widthsButton = button("Reported sizes", "", () => view(false));
    views.append(fitButton, widthsButton);

    const fitNote = element("p", "fc-cmp-note", "Each cell shows the share of " + number.format(reports) + " reports meeting both minimum dimensions of available screen space.");
    const matrix = element("table", "fc-cmp-heat");
    matrix.setAttribute("aria-label", "Layout coverage by minimum available width and height in pixels");
    const widthThresholds = [1280,1440,1600,1920];
    const heightThresholds = [720,800,900,1024,1080];
    const head = matrix.createTHead().insertRow();
    const corner = element("th", "", "Height ↓");
    corner.scope = "col";
    head.append(corner);
    for (const w of widthThresholds) {
      const th = element("th", "", number.format(w));
      th.scope = "col";
      head.append(th);
    }
    const viewport = element("div", "fc-cmp-matrix");
    const body = matrix.createTBody();
    const readout = element("p", "fc-cmp-readout");
    readout.setAttribute("aria-live", "polite");
    const cells = [];
    let picked;
    for (const h of heightThresholds) {
      const row = body.insertRow();
      const label = element("th", "", number.format(h));
      label.scope = "row";
      row.append(label);
      for (const w of widthThresholds) {
        const count = total(pairs.filter(p => p.width >= w && p.height >= h).map(p => p.count));
        const share = count / reports;
        const cell = button(percentage.format(share), "fc-cmp-cell", () => selectCell(cell));
        cell.style.setProperty("--fc-depth", (3 + share * share * 49).toFixed(1) + "%");
        const detail = number.format(w) + " × " + number.format(h) + " px or larger · " + number.format(count) + " of " + number.format(reports) + " reports (" + percentage.format(share) + ")";
        cell.setAttribute("aria-label", detail);
        cell.setAttribute("aria-pressed", "false");
        cell.addEventListener("focus", () => selectCell(cell));
        if (w === 1440 && h === 900) picked = cell;
        cells.push(cell);
        row.insertCell().append(cell);
      }
    }
    function selectCell(selected) {
      for (const cell of cells) cell.setAttribute("aria-pressed", String(cell === selected));
      readout.textContent = selected.getAttribute("aria-label");
    }
    selectCell(picked);
    viewport.append(element("p", "fc-cmp-axis", "Minimum width (px) →"), matrix);
    fit.append(fitNote, viewport, readout);

    const widthChooser = selector("Available width", [["all","All widths"], ...[...countWidths.keys()].sort((a,b)=>a-b).map(w=>[String(w),number.format(w)+" px"])], "all");
    const widthTitle = element("p", "fc-cmp-note");
    widthTitle.setAttribute("aria-live", "polite");
    const list = element("div", "fc-cmp-ranks");
    list.setAttribute("aria-label", "Screen-size distribution");
    const more = button("", "fc-cmp-link", () => { expanded = !expanded; updateWidths(); });
    let expanded = false;
    const shareOf = n => percentage.format(n/reports);
    function selectWidth(value) {
      widthChooser.select.value = value;
      expanded = false;
      updateWidths();
    }
    function updateWidths() {
      const all = widthChooser.select.value === "all";
      const w = Number(widthChooser.select.value);
      const items = all ? ranked : pairs.filter(p => p.width === w).sort((a,b) => b.count-a.count || a.height-b.height).map(p => [p.height,p.count]);
      widthTitle.textContent = all
        ? countWidths.size + " widths across " + number.format(reports) + " reports. Select a width to see its reported heights."
        : number.format(w) + " px wide · " + number.format(countWidths.get(w)) + " of " + number.format(reports) + " reports (" + shareOf(countWidths.get(w)) + ") · " + items.length + (items.length === 1 ? " reported height" : " reported heights");
      const fragment = document.createDocumentFragment();
      for (const [dimension,count] of expanded ? items : items.slice(0,6)) {
        const row = element("div","fc-cmp-rank");
        const label = all ? number.format(dimension)+" px" : number.format(w)+" × "+number.format(dimension);
        const caption = all ? button(label, "fc-cmp-width-link", () => { selectWidth(String(dimension)); widthChooser.select.focus(); }) : element("span", "", label);
        const value = element("span", "fc-cmp-count", number.format(count) + " · " + shareOf(count));
        row.append(caption, mark(count, reports, "first"), value);
        fragment.append(row);
      }
      list.replaceChildren(fragment);
      list.setAttribute("aria-label", all ? "Available widths ranked by reports" : "Exact heights for " + w + " pixels wide");
      more.hidden = items.length <= 6;
      more.textContent = expanded ? "Show top 6" : "Show all " + items.length + (all ? " widths" : " heights");
      more.setAttribute("aria-expanded", String(expanded));
    }
    const guide = element("div", "fc-cmp-rankhead");
    guide.append(element("span","","Reported size (px)"), element("span","","Reports · share of all"));
    widthChooser.select.addEventListener("change", () => selectWidth(widthChooser.select.value));
    widths.append(widthChooser.field, widthTitle, guide, list, more);
    root.append(views, fit, widths);
    updateWidths();
    view(true);
  };
})();
