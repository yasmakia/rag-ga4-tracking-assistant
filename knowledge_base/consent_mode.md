# Consent Mode v2

## What Consent Mode does
Consent Mode lets Google tags adjust their behaviour depending on the user's consent choices. Since March 2024, Consent Mode v2 is required for advertisers using Google Ads and Google Analytics audiences with users in the European Economic Area.

## Consent types
Consent Mode v2 uses four main parameters: `ad_storage`, `analytics_storage`, `ad_user_data` and `ad_personalization`. Each is set to `granted` or `denied`.

## Default and update commands
A default consent state must be set before any Google tag fires, for example with `gtag('consent', 'default', {...})` or a Consent Initialization trigger in GTM. When the user makes a choice in the cookie banner (CMP), an `update` command changes the state.

## Basic vs advanced implementation
In basic Consent Mode, Google tags do not load at all until the user consents. In advanced Consent Mode, tags load and send cookieless pings when consent is denied, which allows Google to model the missing conversions and behaviour.

## Checking consent in GTM
Tag Assistant preview mode has a Consent tab showing the default and updated state for each consent type at each event. If `analytics_storage` stays `denied`, GA4 does not set its cookies.
