package com.tourlink.business.repository;

import com.tourlink.business.domain.Business;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.stereotype.Repository;

import java.util.List;
import java.util.UUID;

@Repository
public interface BusinessRepository extends JpaRepository<Business, UUID> {
    List<Business> findByTenantId(UUID tenantId);
    List<Business> findByCategory(String category);
}
