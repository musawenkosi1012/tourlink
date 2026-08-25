package com.tourlink.ai.provider;

/**
 * Provider-agnostic AI abstraction interface for TourLink.
 * React MUST NEVER call external AI APIs directly.
 * Allows switching between Gemini, OpenAI, Anthropic or Local LLMs via configuration.
 */
public interface AiProvider {
    <T> T generate(String prompt, Class<T> responseType);
}
