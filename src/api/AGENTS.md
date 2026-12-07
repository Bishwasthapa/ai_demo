# API Rules
- Validate all request inputs with Pydantic.
- Avoid database queries inside loops; use batched queries.
- Return `404` rather than `403` on unauthorized resource lookups.
