# ChangeLog

## 0.2.2 (12/15/2026)

### Changed

- GraphQL client methods pass variables to the generated ariadne-codegen client by keyword, in that client's parameter order. Method signatures are unchanged.

## 0.2.1 (12/14/2026)

### Changed

- Regenerated from the latest SDK definitions. No public API changes.

## 0.2.0 (11/26/2026)

### Breaking changes

- Removed the `http_allowed_hosts` argument of `OffersAndLeadsConfiguration`. Plain `http` is now accepted only for loopback hosts (`127.0.0.1`, `::1` or `localhost`) that are in `allowed_hosts`; add the host there instead.

### Security

- The Kiota auth provider no longer returns the access token for an untrusted URL. The GraphQL clients raise `ValueError` instead of sending the token when `graphql_base_url` is not trusted, including after it was changed or a host was removed from `allowed_hosts`.

### Added

- `OffersAndLeadsConfiguration.is_trusted_url(url)` and `LOOPBACK_HOSTS` in `ebay_offers_and_leads.configuration`. A URL is trusted when its host is in `allowed_hosts` and it uses `https`, or `http` on a loopback host.

### Changed

- Updated the `negotiation` OpenAPI document to the latest definitions.
- Updated the GraphQL schema to the latest definitions.
- `get_allowed_hosts()` returns hosts lowercased and without IPv6 brackets, so `[::1]` and `::1` match.
- A rejected base URL now says whether the scheme or the host is not trusted.

## 0.1.0 (10/20/2026)

- The following clients were added:
  - `NegotiationClient`
- The following members were added to `OffersAndLeadsClient`:
  - `negotiation`
