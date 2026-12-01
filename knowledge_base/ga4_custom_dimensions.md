# GA4 custom dimensions and metrics

## Why parameters do not appear in reports
Sending an event parameter is not enough to see it in standard reports or Explorations. You must register it as a custom dimension (text values) or custom metric (numeric values) in Admin > Custom definitions. Data is only available from the moment of registration; it is not applied retroactively.

## Scopes
- Event-scoped custom dimensions describe a single event (e.g. `form_name`).
- User-scoped custom dimensions describe the user and come from user properties (e.g. `customer_tier`), set with `user_properties` or the `set` command.
- Item-scoped custom dimensions describe products in ecommerce `items` arrays.

## Limits
A standard GA4 property allows 50 event-scoped custom dimensions, 25 user-scoped custom dimensions, 10 item-scoped custom dimensions and 50 custom metrics. GA4 360 properties have higher limits.

## Debugging data that appears late
Standard reports can take 24 to 48 hours to process data. To check that a parameter is received immediately, use DebugView or the Realtime report instead of waiting for standard reports.
