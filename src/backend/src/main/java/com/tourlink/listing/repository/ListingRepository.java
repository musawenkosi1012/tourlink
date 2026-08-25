package com.tourlink.listing.repository;

import com.tourlink.listing.domain.Listing;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.stereotype.Repository;

import java.math.BigDecimal;
import java.util.List;
import java.util.UUID;

@Repository
public interface ListingRepository extends JpaRepository<Listing, UUID> {
    List<Listing> findByDestinationId(UUID destinationId);
    List<Listing> findByListingType(String listingType);
    List<Listing> findByDestinationIdAndListingType(UUID destinationId, String listingType);
    List<Listing> findByPriceUsdLessThanEqual(BigDecimal maxPrice);
}
