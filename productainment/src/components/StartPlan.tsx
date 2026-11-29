import { PLAN_DAYS, PRICE_LABEL } from "@/lib/limits";
import { trialLabel } from "@/lib/trial";

// The box that sends an artist to Stripe Checkout, with or without a free trial.
export function StartPlan({ days }: { days: number }) {
  const free = trialLabel(days);
  return (
    <>
      <h2 className="text-xl font-semibold">
        {days ? `Try the full plan free for ${free}` : `Start your ${PLAN_DAYS}-day plan`}
      </h2>
      <p className="text-sm text-muted">
        {days
          ? `Unlimited songs and all ${PLAN_DAYS} days. You add a card to start. Cancel before your ${free} are up and you pay nothing. Keep it, and it's ${PRICE_LABEL} after that.`
          : `Unlimited songs and all ${PLAN_DAYS} days for ${PRICE_LABEL}. Cancel anytime.`}
      </p>
      <form action="/api/stripe/checkout" method="post">
        <button className="btn">{days ? "Start my free trial" : "Start the full plan"}</button>
      </form>
    </>
  );
}
