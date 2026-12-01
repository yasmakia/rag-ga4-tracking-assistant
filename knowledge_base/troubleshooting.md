# Tracking troubleshooting checklist

## GA4 shows no data
1. Check that the measurement ID in the Google tag matches the data stream (Admin > Data streams).
2. Open GTM preview mode and verify the Google tag fires on page load.
3. Check the Realtime report or DebugView.
4. Check the consent state: with `analytics_storage` denied and basic Consent Mode, nothing is sent.
5. Check internal traffic or developer traffic filters that might exclude your own visits.

## Using DebugView
DebugView (Admin > DebugView) shows events from devices in debug mode. Debug mode is enabled automatically when using GTM preview mode, with the Google Analytics Debugger extension, or by sending the `debug_mode: true` parameter.

## Duplicate page views
Duplicate `page_view` events usually come from the GA4 tag being installed twice (hardcoded gtag.js plus GTM), or from single-page applications where both the default page view and a history change trigger fire. Keep one implementation and, for SPAs, use the "page changes based on browser history events" option carefully.

## (not set) values
`(not set)` appears when a dimension has no value for an event, for example a landing page for sessions without a `page_view`, or a custom dimension that was registered after data was collected.

## Self-referrals
If your own domain or a payment provider appears as a referral source, add it to the list of unwanted referrals (Admin > Data streams > Configure tag settings > List unwanted referrals).
