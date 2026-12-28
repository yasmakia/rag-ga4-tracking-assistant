# GA4 event model

## Everything is an event
In Google Analytics 4 (GA4), every interaction is recorded as an event. There are no "hit types" like in Universal Analytics: a page view is the `page_view` event, a purchase is the `purchase` event. Each event can carry up to 25 event parameters.

## Event categories
GA4 has four categories of events:
- Automatically collected events (e.g. `first_visit`, `session_start`, `user_engagement`), sent by the GA4 tag without configuration.
- Enhanced measurement events (e.g. `scroll`, `click` for outbound links, `file_download`, `video_start`, `view_search_results`, `form_start`), toggled in the web data stream settings.
- Recommended events (e.g. `login`, `sign_up`, `add_to_cart`, `begin_checkout`, `purchase`, `generate_lead`), with names and parameters defined by Google. Using the recommended names unlocks standard reports.
- Custom events, any name you define yourself.

## Naming rules
Event names are case sensitive, must start with a letter, can contain letters, numbers and underscores, and are limited to 40 characters. Do not use reserved prefixes such as `google_`, `ga_` or `firebase_`. Web data streams have no limit on the number of distinct event names; the limit of 500 applies to app data streams, per app user.

## Enhanced measurement scroll event
The enhanced measurement `scroll` event only fires once per page, when the user reaches 90% of the page depth. To track 25%, 50% or 75% depth you need a custom implementation, usually with a Scroll Depth trigger in Google Tag Manager.
