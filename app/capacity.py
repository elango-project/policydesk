"""Back-of-the-envelope capacity and cost estimates. Every input is an assumption."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Load:
    users: int = 10_000
    daily_active_share: float = 0.20
    questions_per_active_user: float = 5
    peak_hour_share: float = 0.15
    burst_factor: float = 5
    input_tokens: int = 3_000
    output_tokens: int = 500
    model_seconds: float = 2.0
    cache_hit_share: float = 0.0
    price_input_per_million: float = 0.30
    price_output_per_million: float = 2.50


def estimate(load: Load) -> dict[str, float]:
    """Estimate request rates, concurrent model calls, token volume, and model cost."""
    # Total daily questions = total users * active fraction * questions per active user.
    questions = load.users * load.daily_active_share * load.questions_per_active_user
    # Peak arrival rate spreads the peak hour's share of daily questions over 3,600 seconds.
    peak = questions * load.peak_hour_share / 3_600
    # Burst arrival rate multiplies peak rate by the short-spike burst factor.
    burst = peak * load.burst_factor
    # Only cache misses trigger a model call.
    calls = questions * (1 - load.cache_hit_share)
    # Daily token volume equals model calls multiplied by per-call input/output tokens.
    input_tokens = calls * load.input_tokens
    output_tokens = calls * load.output_tokens
    # Daily model cost sums input and output token charges priced per 1,000,000 tokens.
    cost_day = (
        input_tokens * load.price_input_per_million
        + output_tokens * load.price_output_per_million
    ) / 1_000_000
    return {
        "questions_per_day": questions,
        # Average arrival rate spreads daily questions evenly across 86,400 seconds in a day.
        "average_per_second": questions / 86_400,
        "peak_per_second": peak,
        "burst_per_second": burst,
        # Little's law: calls in flight = uncached burst arrival rate * model latency (seconds).
        "model_calls_in_flight": burst * (1 - load.cache_hit_share) * load.model_seconds,
        "input_tokens_per_day": input_tokens,
        "output_tokens_per_day": output_tokens,
        "model_cost_per_day": cost_day,
        # Monthly model cost multiplies daily cost by 30 days.
        "model_cost_per_month": cost_day * 30,
    }


def price_per_user(
    model_month: float, fixed_month: float, users: int, gross_margin: float
) -> dict[str, float]:
    """Return monthly cost and price per user needed to achieve gross_margin."""
    if users <= 0 or not 0 <= gross_margin < 1:
        raise ValueError("users must be positive and margin between 0 and 1")
    # Cost per user splits total monthly model + fixed infrastructure cost across all users.
    cost = (model_month + fixed_month) / users
    # Price per user divides cost by (1 - gross_margin) so (price - cost) / price = margin.
    return {"cost_per_user": cost, "price_per_user": cost / (1 - gross_margin)}
