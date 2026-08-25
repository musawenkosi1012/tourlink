package com.tourlink.listing.controller;

import com.tourlink.listing.domain.Listing;
import com.tourlink.listing.repository.ListingRepository;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;

import java.math.BigDecimal;
import java.util.List;
import java.util.UUID;

@RestController
@RequestMapping("/api/v1/listings")
public class ListingController {

    private final ListingRepository listingRepository;

    public ListingController(ListingRepository listingRepository) {
        this.listingRepository = listingRepository;
    }

    @GetMapping
    public ResponseEntity<List<Listing>> getListings(
            @RequestParam(required = false) UUID destinationId,
            @RequestParam(required = false) String listingType,
            @RequestParam(required = false) BigDecimal maxPrice) {
        
        if (destinationId != null && listingType != null) {
            return ResponseEntity.ok(listingRepository.findByDestinationIdAndListingType(destinationId, listingType));
        } else if (destinationId != null) {
            return ResponseEntity.ok(listingRepository.findByDestinationId(destinationId));
        } else if (listingType != null) {
            return ResponseEntity.ok(listingRepository.findByListingType(listingType));
        } else if (maxPrice != null) {
            return ResponseEntity.ok(listingRepository.findByPriceUsdLessThanEqual(maxPrice));
        }
        return ResponseEntity.ok(listingRepository.findAll());
    }

    @GetMapping("/{id}")
    public ResponseEntity<Listing> getListingById(@PathVariable UUID id) {
        Listing listing = listingRepository.findById(id)
                .orElseThrow(() -> new IllegalArgumentException("Listing not found."));
        return ResponseEntity.ok(listing);
    }
}
