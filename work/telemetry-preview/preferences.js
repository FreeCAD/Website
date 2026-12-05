(() => {
  'use strict';

  const settings = [
    ['workbench_default', 'Which workbench is set to open at startup?', 'startup'],
    ['ui_toolbar_icon_size', 'Which toolbar icon sizes are configured?', 'columns'],
    ['navigation_style', 'Which navigation style is selected?', 'ranking'],
    ['navigation_orbit_style', 'How is the 3D view set to orbit?', 'orbit'],
    ['theme', 'Which interface theme is selected?', 'ranking'],
    ['language', 'Which language is the interface set to?', 'ranking']
  ];

  const palette = ['var(--blue)', 'var(--teal)', 'var(--purple)', 'var(--orange)', 'var(--muted)'];
  const integers = new Intl.NumberFormat('en', { maximumFractionDigits: 0 });
  const percentages = new Intl.NumberFormat('en', {
    style: 'percent', minimumFractionDigits: 1, maximumFractionDigits: 1
  });
  let nextInstance = 0;

  function el(tag, className, text) {
    const node = document.createElement(tag);
    if (className) node.className = className;
    if (text !== undefined) node.textContent = text;
    return node;
  }

  function noun(count, singular, plural = singular + 's') {
    return integers.format(count) + ' ' + (count === 1 ? singular : plural);
  }

  function optionsFor(field, data) {
    const labelFor = { PartDesign: 'Part Design', '$LastModule': 'Reopen last workbench', unset: 'Unset' };
    return Object.entries(data[field] || {})
      .filter(([, count]) => Number.isSafeInteger(count) && count >= 0)
      .map(([key, count]) => ({
        key,
        label: field === 'ui_toolbar_icon_size' ? key + ' px'
          : Object.hasOwn(labelFor, key) ? labelFor[key] : key.replaceAll('_', ' '),
        count
      }))
      .sort((a, b) => b.count - a.count || a.label.localeCompare(b.label, 'en'));
  }

  function takeaway(choices, total, type) {
    const [first, second] = choices;
    const share = count => percentages.format(count / total);
    if (!second) return first.label + ' appears in every report for this setting.';
    if (type === 'startup') {
      return first.label + ' accounts for ' + share(first.count) + ' of reports. The other ' +
        noun(choices.length - 1, 'choice') + ' together account for ' + share(total - first.count) + '.';
    }
    if (type === 'orbit') {
      return first.label + ' and ' + second.label + ' together account for ' +
        share(first.count + second.count) + ' of reports.';
    }
    if (type === 'columns') {
      return first.label + ' is the most common size (' + share(first.count) + '), followed by ' +
        second.label + ' (' + share(second.count) + ').';
    }
    return first.label + ' leads at ' + share(first.count) + ', followed by ' +
      second.label + ' at ' + share(second.count) + '.';
  }

  function makeTable(label, headings) {
    const table = el('table', 'fct-table');
    table.setAttribute('aria-label', label);
    const head = table.createTHead().insertRow();
    for (const title of headings) {
      const th = el('th', '', title);
      th.scope = 'col';
      head.append(th);
    }
    return table;
  }

  function addChoice(row, text) {
    const th = el('th', '', text);
    th.scope = 'row';
    row.append(th);
  }

  function addNumbers(row, item, total) {
    row.append(el('td', 'fct-num', percentages.format(item.count / total)),
      el('td', 'fct-num', integers.format(item.count)));
  }

  function exactChoices(choices, total, question) {
    const details = el('details', 'fct-details');
    details.append(el('summary', '', 'Counts and shares for all ' + noun(choices.length, 'choice')));
    const table = makeTable(question, ['Choice', 'Share', 'Reports']);
    const body = table.createTBody();
    for (const item of choices) {
      const row = body.insertRow();
      addChoice(row, item.label);
      addNumbers(row, item, total);
    }
    details.append(table);
    return details;
  }

  function legend(choices, total) {
    const list = el('ul', 'fct-legend');
    choices.forEach((item, index) => {
      const li = el('li');
      const swatch = el('span', 'fct-swatch');
      swatch.style.backgroundColor = palette[index % palette.length];
      swatch.setAttribute('aria-hidden', 'true');
      li.append(swatch, el('span', 'fct-legend-name', item.label),
        el('strong', 'fct-num', percentages.format(item.count / total)));
      list.append(li);
    });
    return list;
  }

  function startupChart(choices, total) {
    const groups = [choices[0]];
    if (choices.length > 1) groups.push({ label: 'Other choices', count: total - choices[0].count });
    const block = el('div', 'fct-startup');
    const strip = el('div', 'fct-strip');
    strip.setAttribute('aria-hidden', 'true');
    groups.forEach((item, index) => {
      const segment = el('span');
      segment.style.width = (100 * item.count / total) + '%';
      segment.style.backgroundColor = palette[index];
      strip.append(segment);
    });
    block.append(strip, legend(groups, total));
    return block;
  }

  function columns(choices, total) {
    const frame = el('div', 'fct-columns');
    frame.append(el('span', 'fct-axis-title', 'Share of reports'));
    const plot = el('div', 'fct-column-box');
    const axis = el('div', 'fct-axis');
    axis.setAttribute('aria-hidden', 'true');
    for (const value of [100, 75, 50, 25, 0]) axis.append(el('span', '', value + '%'));
    const group = el('ol', 'fct-column-list');
    group.setAttribute('aria-label', 'Toolbar icon size in pixels, share of reports');
    for (const item of choices) {
      const pct = percentages.format(item.count / total);
      const column = el('li', 'fct-column');
      column.setAttribute('aria-label', item.label + ', ' + noun(item.count, 'report') + ', ' + pct);
      const fill = el('div', 'fct-column-fill');
      fill.style.height = (100 * item.count / total) + '%';
      const value = el('span', 'fct-column-value', pct);
      const name = el('span', 'fct-column-name', item.key);
      fill.setAttribute('aria-hidden', 'true');
      name.setAttribute('aria-hidden', 'true');
      fill.append(value);
      column.append(fill, name);
      group.append(column);
    }
    plot.append(axis, group);
    frame.append(plot, el('span', 'fct-column-caption', 'Toolbar icon size (px)'));
    return frame;
  }

  function orbitChart(choices, total) {
    const block = el('div', 'fct-orbit');
    const ring = el('div', 'fct-ring');
    ring.setAttribute('aria-hidden', 'true');
    let cumulative = 0;
    const stops = choices.map((item, index) => {
      const start = 100 * cumulative / total;
      cumulative += item.count;
      return palette[index % palette.length] + ' ' + start + '% ' + (100 * cumulative / total) + '%';
    });
    ring.style.backgroundImage = 'conic-gradient(' + stops.join(', ') + ')';
    const center = el('div', 'fct-ring-center');
    center.append(el('strong', '', integers.format(total)), el('span', '', 'reports'));
    ring.append(center);
    block.append(ring, legend(choices, total));
    return block;
  }

  function ranking(choices, total, question, id) {
    const block = el('div', 'fct-ranking');
    const table = makeTable(question, ['Choice', 'Share', 'Reports']);
    table.classList.add('fct-ranked-table');
    const body = table.createTBody();
    body.id = id + '-choices';
    const remaining = [];
    choices.forEach((item, index) => {
      const row = body.insertRow();
      addChoice(row, item.label);
      const share = el('td', 'fct-ranked-share');
      const contents = el('div', 'fct-ranked-measure');
      const track = el('span', 'fct-track');
      track.setAttribute('aria-hidden', 'true');
      const fill = el('span');
      fill.style.width = (100 * item.count / total) + '%';
      track.append(fill);
      contents.append(track, el('span', 'fct-num', percentages.format(item.count / total)));
      share.append(contents);
      row.append(share, el('td', 'fct-num', integers.format(item.count)));
      if (index >= 5) {
        row.hidden = true;
        remaining.push(row);
      }
    });
    block.append(table);
    if (remaining.length) {
      const button = el('button', 'fct-expand');
      button.type = 'button';
      button.setAttribute('aria-controls', body.id);
      const showLabel = 'Show ' + noun(remaining.length, 'more choice', 'more choices');
      button.textContent = showLabel;
      button.setAttribute('aria-expanded', 'false');
      button.addEventListener('click', () => {
        const open = button.getAttribute('aria-expanded') === 'false';
        for (const row of remaining) row.hidden = !open;
        button.setAttribute('aria-expanded', String(open));
        button.textContent = open ? 'Show fewer choices' : showLabel;
      });
      block.append(button);
    }
    return block;
  }

  window.renderPreferences = function renderPreferences(container, data) {
    const instance = ++nextInstance;
    container.classList.add('fct-preferences');
    const result = document.createDocumentFragment();
    for (const [field, question, type] of settings) {
      const choices = optionsFor(field, data);
      const total = choices.reduce((sum, item) => sum + item.count, 0);
      const id = 'fct-pref-' + instance + '-' + field;
      const section = el('section', 'fct-question');
      const heading = el('h3', '', question);
      heading.id = id;
      section.setAttribute('aria-labelledby', id);
      const intro = el('div', 'fct-intro');
      intro.append(heading, el('p', 'fct-sample', noun(total, 'report') + ' · ' + noun(choices.length, 'choice')));
      section.append(intro);
      if (total) {
        intro.append(el('p', 'fct-takeaway', takeaway(choices, total, type)));
        const chart = el('div', 'fct-chart');
        if (type === 'ranking') {
          chart.append(ranking(choices, total, question, id));
        } else {
          const ordered = type === 'columns'
            ? [...choices].sort((a, b) => Number(a.key) - Number(b.key)) : choices;
          if (type === 'startup') chart.append(startupChart(ordered, total));
          if (type === 'columns') chart.append(columns(ordered, total));
          if (type === 'orbit') chart.append(orbitChart(ordered, total));
          chart.append(exactChoices(ordered, total, question));
        }
        section.append(chart);
      } else {
        section.append(el('p', 'fct-takeaway', 'No reports are available for this setting.'));
      }
      result.append(section);
    }
    container.replaceChildren(result);
  };
})();
