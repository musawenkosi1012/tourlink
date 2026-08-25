package com.tourlink.ai.controller;

import com.tourlink.ai.service.AIGatewayService;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;

import java.util.Map;

@RestController
@RequestMapping("/api/v1/ai")
public class AIController {

    private final AIGatewayService aiGatewayService;

    public AIController(AIGatewayService aiGatewayService) {
        this.aiGatewayService = aiGatewayService;
    }

    @PostMapping("/parse-intent")
    public ResponseEntity<Map<String, Object>> parseIntent(@RequestBody Map<String, String> request) {
        String prompt = request.get("prompt");
        if (prompt == null || prompt.trim().isEmpty()) {
            throw new IllegalArgumentException("Prompt cannot be empty.");
        }
        return ResponseEntity.ok(aiGatewayService.parseIntent(prompt));
    }

    @PostMapping("/generate-itinerary")
    public ResponseEntity<Map<String, Object>> generateItinerary(@RequestBody Map<String, String> request) {
        String prompt = request.get("prompt");
        if (prompt == null || prompt.trim().isEmpty()) {
            throw new IllegalArgumentException("Prompt cannot be empty.");
        }
        return ResponseEntity.ok(aiGatewayService.generateGroundedItinerary(prompt));
    }
}
