import { NextResponse, type NextRequest } from "next/server";
import { siteUrl } from "@/lib/env";
import { stripe } from "@/lib/stripe";
import { requireUser } from "@/lib/supabase/server";
import { ARTIST_COOKIE, isArtistCode, trialDays } from "@/lib/trial";

export async function POST(request: NextRequest) {
  const { supabase, user } = await requireUser();
  if (!user) return NextResponse.redirect(new URL("/login", request.url), 303);

  const { data: profile } = await supabase
    .from("profiles")
    .select("stripe_customer_id")
    .eq("id", user.id)
    .single();

  const artist = isArtistCode(request.cookies.get(ARTIST_COOKIE)?.value);
  const days = trialDays(artist, profile?.stripe_customer_id);

  const site = siteUrl();
  const session = await stripe.checkout.sessions.create({
    mode: "subscription",
    line_items: [{ price: process.env.STRIPE_PRICE_ID!, quantity: 1 }],
    client_reference_id: user.id,
    // A card is always taken, so the plan keeps running at $12/month when the trial ends.
    payment_method_collection: "always",
    ...(days > 0 ? { subscription_data: { trial_period_days: days } } : {}),
    ...(profile?.stripe_customer_id
      ? { customer: profile.stripe_customer_id }
      : { customer_email: user.email }),
    success_url: `${site}/dashboard?upgraded=1`,
    cancel_url: `${site}/dashboard`,
  });

  return NextResponse.redirect(session.url!, 303);
}
