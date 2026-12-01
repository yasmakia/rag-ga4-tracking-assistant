# GA4 key events and ecommerce

## Key events (formerly conversions)
In 2024 Google renamed "conversions" to "key events" in GA4. You mark any event as a key event in Admin > Events or Admin > Key events. The term "conversion" is now reserved for key events imported into Google Ads. A key event is counted once per event by default, but you can choose "once per session" counting.

## Ecommerce events
The recommended ecommerce funnel is: `view_item_list`, `select_item`, `view_item`, `add_to_cart`, `view_cart`, `begin_checkout`, `add_shipping_info`, `add_payment_info`, `purchase`, and `refund`. Each event carries an `items` array, where each item has at least `item_id` or `item_name`.

## Purchase event parameters
The `purchase` event should include `transaction_id`, `value`, `currency` and `items`. The `currency` parameter is required when `value` is set, otherwise revenue is not calculated. The `transaction_id` is used to deduplicate purchases: GA4 ignores a second purchase with the same transaction ID for the same user.

## Clearing the ecommerce object in the data layer
When pushing ecommerce data to the data layer for Google Tag Manager, push `{ecommerce: null}` before each new ecommerce event. This prevents items from a previous event being merged into the next one.
