package com.tourlink.bookings.controller;

import com.tourlink.bookings.domain.Booking;
import com.tourlink.bookings.repository.BookingRepository;
import org.springframework.http.HttpStatus;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;

import java.math.BigDecimal;
import java.time.LocalDate;
import java.util.List;
import java.util.Map;
import java.util.UUID;

@RestController
@RequestMapping("/api/v1/bookings")
public class BookingController {

    private final BookingRepository bookingRepository;

    public BookingController(BookingRepository bookingRepository) {
        this.bookingRepository = bookingRepository;
    }

    @PostMapping
    public ResponseEntity<Booking> createBooking(@RequestBody Map<String, Object> request) {
        UUID userId = UUID.fromString((String) request.get("user_id"));
        UUID businessId = UUID.fromString((String) request.get("business_id"));
        LocalDate date = LocalDate.parse((String) request.get("booking_date"));
        Integer guests = Integer.parseInt(request.getOrDefault("guests_count", "1").toString());
        BigDecimal price = new BigDecimal(request.get("total_price_usd").toString());

        String ref = "TL-" + LocalDate.now().getYear() + "-" + UUID.randomUUID().toString().substring(0, 8).toUpperCase();
        Booking booking = new Booking(ref, userId, businessId, date, guests, price);

        return ResponseEntity.status(HttpStatus.CREATED).body(bookingRepository.save(booking));
    }

    @GetMapping
    public ResponseEntity<List<Booking>> getBookings(@RequestParam(required = false) UUID userId, @RequestParam(required = false) UUID businessId) {
        if (userId != null) {
            return ResponseEntity.ok(bookingRepository.findByUserId(userId));
        } else if (businessId != null) {
            return ResponseEntity.ok(bookingRepository.findByBusinessId(businessId));
        }
        return ResponseEntity.ok(bookingRepository.findAll());
    }

    @PutMapping("/{id}/status")
    public ResponseEntity<Booking> updateStatus(@PathVariable UUID id, @RequestBody Map<String, String> body) {
        Booking booking = bookingRepository.findById(id)
                .orElseThrow(() -> new IllegalArgumentException("Booking not found."));
        booking.setStatus(body.get("status"));
        return ResponseEntity.ok(bookingRepository.save(booking));
    }
}
