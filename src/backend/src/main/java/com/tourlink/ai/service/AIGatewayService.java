package com.tourlink.ai.service;

import com.tourlink.destination.domain.Destination;
import com.tourlink.destination.repository.DestinationRepository;
import com.tourlink.listing.domain.Listing;
import com.tourlink.listing.repository.ListingRepository;
import org.springframework.stereotype.Service;

import java.math.BigDecimal;
import java.util.*;

@Service
public class AIGatewayService {

    private final DestinationRepository destinationRepository;
    private final ListingRepository listingRepository;

    public AIGatewayService(DestinationRepository destinationRepository, ListingRepository listingRepository) {
        this.destinationRepository = destinationRepository;
        this.listingRepository = listingRepository;
    }

    public Map<String, Object> parseIntent(String prompt) {
        Map<String, Object> intent = new HashMap<>();
        String lower = prompt.toLowerCase();

        if (lower.contains("victoria falls") || lower.contains("falls")) {
            intent.put("destination", "Victoria Falls");
        } else if (lower.contains("hwange")) {
            intent.put("destination", "Hwange National Park");
        } else if (lower.contains("kariba")) {
            intent.put("destination", "Lake Kariba");
        } else if (lower.contains("great zimbabwe") || lower.contains("masvingo")) {
            intent.put("destination", "Great Zimbabwe");
        } else {
            intent.put("destination", "Bulawayo / Matobo");
        }

        if (lower.contains("budget") || lower.contains("cheap")) {
            intent.put("budget_tier", "BUDGET");
            intent.put("max_price_usd", 150);
        } else if (lower.contains("luxury")) {
            intent.put("budget_tier", "LUXURY");
            intent.put("max_price_usd", 1000);
        } else {
            intent.put("budget_tier", "MID_RANGE");
            intent.put("max_price_usd", 400);
        }

        intent.put("days", 3);
        intent.put("raw_prompt", prompt);
        return intent;
    }

    public Map<String, Object> generateGroundedItinerary(String prompt) {
        Map<String, Object> intent = parseIntent(prompt);
        String destName = (String) intent.get("destination");

        List<Destination> destinations = destinationRepository.findAll();
        Destination targetDest = destinations.stream()
                .filter(d -> d.getName().equalsIgnoreCase(destName))
                .findFirst()
                .orElse(!destinations.isEmpty() ? destinations.get(0) : new Destination("Victoria Falls", "Matabeleland North", "World Heritage Site", -17.9244, 25.8560, "WATERFALL"));

        List<Listing> listings = listingRepository.findByDestinationId(targetDest.getId());
        if (listings.isEmpty()) {
            listings = listingRepository.findAll();
        }

        // Separate by types
        Listing lodging = listings.stream().filter(l -> "ACCOMMODATION".equalsIgnoreCase(l.getListingType())).findFirst().orElse(null);
        Listing restaurant = listings.stream().filter(l -> "RESTAURANT".equalsIgnoreCase(l.getListingType())).findFirst().orElse(null);
        Listing activity = listings.stream().filter(l -> "ACTIVITY".equalsIgnoreCase(l.getListingType())).findFirst().orElse(null);
        Listing transport = listings.stream().filter(l -> "TRANSPORT".equalsIgnoreCase(l.getListingType())).findFirst().orElse(null);

        // Calculate deterministic total
        BigDecimal totalCost = BigDecimal.ZERO;
        List<Map<String, Object>> items = new ArrayList<>();

        if (lodging != null) {
            BigDecimal lodgingTotal = lodging.getPriceUsd().multiply(BigDecimal.valueOf(2)); // 2 nights
            totalCost = totalCost.add(lodgingTotal);
            items.add(Map.of("day", 1, "type", "ACCOMMODATION", "title", lodging.getTitle(), "price_usd", lodging.getPriceUsd(), "listing_id", lodging.getId()));
        }
        if (activity != null) {
            totalCost = totalCost.add(activity.getPriceUsd());
            items.add(Map.of("day", 2, "type", "ACTIVITY", "title", activity.getTitle(), "price_usd", activity.getPriceUsd(), "listing_id", activity.getId()));
        }
        if (restaurant != null) {
            totalCost = totalCost.add(restaurant.getPriceUsd());
            items.add(Map.of("day", 2, "type", "RESTAURANT", "title", restaurant.getTitle(), "price_usd", restaurant.getPriceUsd(), "listing_id", restaurant.getId()));
        }
        if (transport != null) {
            totalCost = totalCost.add(transport.getPriceUsd());
            items.add(Map.of("day", 3, "type", "TRANSPORT", "title", transport.getTitle(), "price_usd", transport.getPriceUsd(), "listing_id", transport.getId()));
        }

        Map<String, Object> result = new HashMap<>();
        result.put("title", "3-Day Grounded " + targetDest.getName() + " Experience");
        result.put("destination", targetDest.getName());
        result.put("destination_id", targetDest.getId());
        result.put("currency", "USD");
        result.put("total_cost_usd", totalCost);
        result.put("is_grounded_in_db", true);
        result.put("items", items);

        return result;
    }
}
