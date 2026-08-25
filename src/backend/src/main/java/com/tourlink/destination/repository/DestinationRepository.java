package com.tourlink.destination.repository;

import com.tourlink.destination.domain.Destination;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.data.jpa.repository.Query;
import org.springframework.data.repository.query.Param;
import org.springframework.stereotype.Repository;

import java.util.List;
import java.util.UUID;

@Repository
public interface DestinationRepository extends JpaRepository<Destination, UUID> {
    List<Destination> findByCategory(String category);

    // Geodesic distance formula simulation in SQL
    @Query("SELECT d FROM Destination d WHERE " +
           "(6371 * acos(cos(radians(:lat)) * cos(radians(d.latitude)) * cos(radians(d.longitude) - radians(:lng)) + sin(radians(:lat)) * sin(radians(d.latitude)))) <= :radiusKm")
    List<Destination> findNearbyDestinations(@Param("lat") double lat, @Param("lng") double lng, @Param("radiusKm") double radiusKm);
}
