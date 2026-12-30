document.addEventListener('DOMContentLoaded', () => {
  const form = document.getElementById('donation-form');

  if (!form) return;

  const custom = form.querySelector('#custom-input');
  const currency = form.querySelector('#currency-toggle');
  const symbols = form.querySelectorAll('.currency-symbol');
  const types = form.querySelectorAll('#donation-type input');
  const tiers = form.querySelectorAll('.tiers input[type="radio"]');

  if (!custom) return;

  // Example: /donate/?ref=freecad_app
  const params = new URLSearchParams(window.location.search);
  const ref = params.get('ref');

  const addAttribution = url => {
    if (!ref || !/^[a-zA-Z0-9_-]{1,100}$/.test(ref)) return;

    if (url.hostname === 'donate.stripe.com') {
      url.searchParams.set('client_reference_id', ref);
    } else if (url.hostname === 'github.com' && url.pathname.startsWith('/sponsors/')) {
      url.searchParams.set('metadata_ref', ref);
    } else if (url.hostname === 'opencollective.com') {
      url.searchParams.set('tags', ref);
    } else if (url.hostname === 'www.paypal.com') {
      url.searchParams.set('custom', ref);
    }
  };

  const getAmount = () => {
    if (!custom.value || !custom.checkValidity()) return null;

    const amount = Number(custom.value);

    return Number.isSafeInteger(amount) ? amount : null;
  };

  const updateTiers = () => {
    const amount = getAmount();
    const valid = amount !== null;
    const isMonthly = form.querySelector('#monthly:checked') !== null;
    const active = isMonthly ? '.tiers.monthly input[type="radio"]' : '.tiers.once input[type="radio"]';

    form.classList.toggle('custom-valid', valid);

    form.querySelectorAll(active).forEach(input => {
      const min = Number(input.dataset.min);
      const max = Number(input.dataset.max);
      const selected = valid && (isMonthly ? amount >= min && amount <= max : amount === min);

      input.checked = selected;
      input.closest('label')?.classList.toggle('selected', selected);
    });
  };

  tiers.forEach(input => {
    input.addEventListener('change', () => {
      custom.value = input.value;
      updateTiers();
    });
  });

  custom.addEventListener('input', updateTiers);

  types.forEach(input => {
    input.addEventListener('change', () => {
      tiers.forEach(tier => {
        tier.checked = false;
        tier.closest('label')?.classList.remove('selected');
      });

      updateTiers();
    });
  });

  const currencyButtons = form.querySelectorAll('button[data-currency-links]');
  const getCurrencyLink = button => JSON.parse(button.dataset.currencyLinks)
    .find(entry => entry.code === currency?.value)?.url;

  const updatePaymentMethods = () => {
    currencyButtons.forEach(button => {
      button.disabled = !getCurrencyLink(button);
    });
  };

  // Enter in an input would submit the form with the first payment button, even a hidden one.
  form.addEventListener('keydown', event => {
    if (event.key === 'Enter' && event.target.matches('input')) event.preventDefault();
  });

  form.addEventListener('submit', event => {
    const button = event.submitter;
    const parameter = button?.dataset.amountParam;

    if (!parameter) return;

    event.preventDefault();

    const amount = getAmount();
    const target = button.dataset.currencyLinks ? getCurrencyLink(button) : button.formAction;

    // Never fall back to a payment link for a different currency.
    if (!target || !amount) return;

    const url = new URL(target, location.href);
    const multiplier = Number(button.dataset.amountMultiplier) || 1;
    const currencyParameter = button.dataset.currencyParam;

    if (button.name) url.searchParams.set(button.name, button.value);
    url.searchParams.set(parameter, amount * multiplier);
    if (currencyParameter && currency) url.searchParams.set(currencyParameter, currency.value);

    addAttribution(url);
    window.open(url, '_blank', 'noopener');
  });

  currency?.addEventListener('change', () => {
    updatePaymentMethods();
    const symbol = currency.selectedOptions[0]?.dataset.symbol;

    if (!symbol) return;

    symbols.forEach(element => {
      element.textContent = symbol;
    });
  });

  // Prefill custom amount from URL parameter.
  const presetAmount = Number(params.get('amount'));

  if (
    Number.isSafeInteger(presetAmount) &&
    presetAmount >= Number(custom.min) &&
    presetAmount <= Number(custom.max)
  ) {
    custom.value = presetAmount;
  }

  updatePaymentMethods();
  updateTiers();
});
