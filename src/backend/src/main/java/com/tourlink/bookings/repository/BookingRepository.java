package com.tourlink.bookings.repository;

import com.tourlink.bookings.domain.Booking;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.stereotype.Repository;

import java.util.List;
import java.util.UUID;

@Repository
public interface BookingRepository extends JpaRepository<Booking, UUID> {
    List<Booking> findByUserId(UUID userId);
    List<Booking> findByBusinessId(UUID businessId);
    List<Booking> findByStatus(String status);
}
