# The data layer

## What the data layer is
The data layer is a JavaScript array (`window.dataLayer`) that passes information from the website to Google Tag Manager. Developers push objects into it, and GTM reads them through Data Layer Variables and Custom Event triggers.

## Pushing an event
To send a custom event, the developer runs:
`window.dataLayer = window.dataLayer || []; window.dataLayer.push({event: 'form_submit', form_name: 'contact'});`
In GTM, a Custom Event trigger with event name `form_submit` fires the tag, and a Data Layer Variable named `form_name` reads the parameter.

## Common mistakes
- Overwriting the array with `dataLayer = [...]` after the GTM snippet loads breaks GTM. Always use `push`.
- Pushing data after the tag that needs it has already fired: the variable will be undefined. Push the data before or together with the event.
- Typos and case differences: `Form_Submit` and `form_submit` are different event names.
- Data Layer Variables use dot notation for nested keys, e.g. `ecommerce.transaction_id`.

## Data layer version
Data Layer Variables use Version 2 by default, which merges nested objects recursively. This is why you push `{ecommerce: null}` before a new ecommerce push.
