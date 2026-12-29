/*!
SPDX-License-Identifier: MIT
SPDX-FileCopyrightText: 2026 FreeCAD
SPDX-FileNotice: Part of the Trigo theme for Hugo.
*/

/*
Redirect to Donate page:
*/


const donate = '{{ with (site.GetPage "donate") }}{{ .RelPermalink }}{{ else }}#{{ end }}';

let downloadClicked = false;
let redirectTimer = null;

function cancelRedirect() {
  clearTimeout(redirectTimer);
  redirectTimer = null;
}

function checkRedirect() {
  if (!downloadClicked || document.visibilityState !== 'visible' || !document.hasFocus()) {
    cancelRedirect();
    return;
  }

  if (redirectTimer !== null) return;

  redirectTimer = setTimeout(() => {
    redirectTimer = null;

    if (downloadClicked && document.visibilityState === 'visible' && document.hasFocus()) {
      downloadClicked = false;
      window.location.assign(donate);
    }
  }, 2000);
}

document.querySelectorAll('.link-donate').forEach(link => {
  link.addEventListener('click', () => {
    downloadClicked = true;
    checkRedirect();
  });
});

document.addEventListener('visibilitychange', checkRedirect);
window.addEventListener('focus', checkRedirect);
window.addEventListener('blur', cancelRedirect);

window.addEventListener('pageshow', event => {
  if (!event.persisted) return;

  downloadClicked = false;
  cancelRedirect();
});
