'use strict';

// Progressive enhancement: core content and links work without JavaScript.
document.documentElement.classList.add('js');

// Mobile navigation.
const menuButton = document.querySelector('[data-menu-toggle]');
const navigation = document.querySelector('[data-site-nav]');
if (menuButton && navigation) {
  const mediaQuery = window.matchMedia('(max-width: 768px)');
  const syncMenu = () => {
    const mobile = mediaQuery.matches;
    menuButton.hidden = !mobile;
    if (!mobile) {
      navigation.hidden = false;
      menuButton.setAttribute('aria-expanded', 'false');
    } else {
      navigation.hidden = true;
      menuButton.setAttribute('aria-expanded', 'false');
    }
  };
  // Hide the button by default in HTML/CSS; activate only when JS is available.
  menuButton.addEventListener('click', () => {
    const expanded = menuButton.getAttribute('aria-expanded') === 'true';
    navigation.hidden = expanded;
    menuButton.setAttribute('aria-expanded', String(!expanded));
  });
  document.addEventListener('keydown', event => {
    if (event.key === 'Escape' && menuButton.getAttribute('aria-expanded') === 'true') {
      navigation.hidden = true;
      menuButton.setAttribute('aria-expanded', 'false');
      menuButton.focus();
    }
  });
  // Closing on link activation avoids an open menu after in-page navigation.
  navigation.addEventListener('click', event => {
    if (event.target.closest('a') && mediaQuery.matches) {
      navigation.hidden = true;
      menuButton.setAttribute('aria-expanded', 'false');
    }
  });
  mediaQuery.addEventListener('change', syncMenu);
  syncMenu();
}

// Work page: filter project cards by category without removing them from the DOM.
const filterButtons = document.querySelectorAll('[data-filter]');
const projectCards = document.querySelectorAll('[data-category]');
const filterMessage = document.querySelector('[data-filter-message]');
if (filterButtons.length && projectCards.length) {
  filterButtons.forEach(button => {
    button.addEventListener('click', () => {
      const value = button.dataset.filter;
      filterButtons.forEach(item => item.setAttribute('aria-pressed', String(item === button)));
      let visibleCount = 0;
      projectCards.forEach(card => {
        const show = value === 'all' || card.dataset.category === value;
        card.hidden = !show;
        if (show) visibleCount += 1;
      });
      if (filterMessage) filterMessage.textContent = `${visibleCount} project${visibleCount === 1 ? '' : 's'} shown.`;
    });
  });
}

// Contact page: genuine browser validation, but NO server submission.
const form = document.querySelector('[data-enquiry-form]');
if (form) {
  // Prevent native GET submission with personal data when JavaScript is unavailable.
  const submitButton = form.querySelector('[data-form-submit]');
  if (submitButton) submitButton.disabled = false;
  const fields = Array.from(form.querySelectorAll('[data-validate]'));
  const status = document.querySelector('[data-form-status]');
  const errors = {
    name: 'Please enter your name.',
    email: 'Please enter a valid email address.',
    service: 'Please choose a service.',
    description: 'Please describe your project (at least 20 characters).'
  };
  const validate = field => {
    const value = field.value.trim();
    let valid = value.length > 0;
    if (valid && field.name === 'email') valid = field.validity.valid;
    if (valid && field.name === 'description') valid = value.length >= 20;
    const output = document.getElementById(`${field.id}-error`);
    field.setAttribute('aria-invalid', String(!valid));
    if (output) output.textContent = valid ? '' : (errors[field.name] || 'Please check this field.');
    return valid;
  };
  const handleEdit = event => {
    // A confirmation refers to previously submitted values, so clear it on edit.
    if (status) { status.hidden = true; status.textContent = ''; }
    const field = event.target;
    if (fields.includes(field) && field.getAttribute('aria-invalid') === 'true') {
      validate(field);
    }
  };
  // Event delegation handles both typing and select changes.
  form.addEventListener('input', handleEdit);
  form.addEventListener('change', handleEdit);
  form.addEventListener('submit', event => {
    event.preventDefault(); // No backend: never pretend a message was delivered.
    if (status) { status.hidden = true; status.textContent = ''; }
    const failures = fields.filter(field => !validate(field));
    if (failures.length) {
      failures[0].focus();
      return;
    }
    if (status) {
      status.textContent = 'Demonstration complete: your information passed validation. No enquiry has been sent or stored.';
      status.hidden = false;
      status.focus();
    }
  });
}
