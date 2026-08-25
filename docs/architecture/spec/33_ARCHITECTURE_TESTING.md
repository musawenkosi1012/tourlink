# 33. Automated Architecture Testing (ArchUnit)

Automated ArchUnit unit tests run during build execution to enforce package isolation rules:
- Controllers must reside in `.controller` packages and end with `Controller`.
- Services must reside in `.service` packages and end with `Service`.
- Controllers must not call repositories directly.
