# 21. Media & Asset Storage Architecture

Uploads (business logos, listing photos, verification PDFs) pass through Spring Boot file validation:
- **Max File Size**: 5MB per image, 10MB per verification document.
- **MIME Validation**: Allowed: `image/jpeg`, `image/png`, `application/pdf`.
- **Storage Strategy**: Local filesystem / Docker volume for MVP; S3-compatible object storage abstraction for future scale.
