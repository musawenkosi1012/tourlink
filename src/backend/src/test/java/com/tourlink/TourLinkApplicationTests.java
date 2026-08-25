package com.tourlink;

import com.tourlink.ai.service.AIGatewayService;
import com.tourlink.auth.domain.User;
import com.tourlink.auth.security.JwtTokenProvider;
import com.tourlink.destination.domain.Destination;
import com.tourlink.listing.domain.Listing;
import org.junit.jupiter.api.Test;
import java.math.BigDecimal;
import java.util.Map;
import java.util.UUID;

import static org.junit.jupiter.api.Assertions.*;

public class TourLinkApplicationTests {

    @Test
    void testJwtTokenGenerationAndValidation() {
        JwtTokenProvider provider = new JwtTokenProvider();
        UUID userId = UUID.randomUUID();
        UUID tenantId = UUID.randomUUID();

        String token = provider.generateToken(userId, "tourist@example.com", "ROLE_TOURIST", tenantId);
        assertNotNull(token);
        assertTrue(provider.validateToken(token));
        assertEquals(userId.toString(), provider.getUserIdFromToken(token));
    }

    @Test
    void testUserEntityInvariants() {
        User user = new User("owner@lodge.co.zw", "hashed_secret", "Lodge Manager", "ROLE_BUSINESS_OWNER", UUID.randomUUID());
        assertEquals("owner@lodge.co.zw", user.getEmail());
        assertEquals("ROLE_BUSINESS_OWNER", user.getRole());
        assertNotNull(user.getTenantId());
    }

    @Test
    void testDestinationEntityCoordinates() {
        Destination dest = new Destination("Victoria Falls", "Matabeleland North", "Waterfall", -17.9244, 25.8560, "WATERFALL");
        assertEquals("Victoria Falls", dest.getName());
        assertEquals(-17.9244, dest.getLatitude());
        assertEquals(25.8560, dest.getLongitude());
    }

    @Test
    void testListingDeterministicPricing() {
        Listing listing = new Listing(UUID.randomUUID(), UUID.randomUUID(), "Luxury Safari Room", "ACCOMMODATION", new BigDecimal("250.00"));
        assertEquals(new BigDecimal("250.00"), listing.getPriceUsd());
        assertTrue(listing.getPriceUsd().compareTo(BigDecimal.ZERO) > 0);
    }
}
