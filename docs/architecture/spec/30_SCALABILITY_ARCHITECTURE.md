# 30. Scalability Architecture

- **Backend**: Stateless Spring Boot containers scale horizontally behind Nginx load balancer.
- **Database**: Primary PostgreSQL node handles write operations; read replicas handle heavy search queries.
- **Redis Cache**: Offloads 90% of repeated destination & category queries from PostgreSQL.
