# Google Tag Manager fundamentals

## Tags, triggers and variables
Google Tag Manager (GTM) is built on three objects. A tag is code that sends data (for example a GA4 event tag). A trigger defines when a tag fires (page view, click, custom event, timer...). A variable holds a value used by tags and triggers (for example Page URL, Click Text, or a Data Layer Variable).

## The Google tag and GA4 event tags
To set up GA4 in GTM, create a Google tag with your measurement ID (format `G-XXXXXXX`) firing on all pages (Initialization - All Pages is recommended). Then create "Google Analytics: GA4 Event" tags for each custom event, referencing the same measurement ID.

## Preview mode
Preview mode (Tag Assistant) lets you test a container before publishing. It shows, for each event in the data layer, which tags fired, which did not fire, and the value of every variable. Changes are only live for visitors after you click Submit and publish a version.

## Versions and workspaces
Every publication creates a container version that can be rolled back. Workspaces allow several people to work on changes in parallel; conflicts are resolved when updating a workspace.
