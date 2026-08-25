# 31. Database Migration Strategy (Liquibase)

- **Migration Tool**: Liquibase XML/SQL change sets stored in `src/backend/src/main/resources/db/changelog/`.
- **Rules**: Production schema mutations MUST pass through versioned changelogs (`db.changelog-master.xml`). Manual database manipulation is strictly prohibited.
