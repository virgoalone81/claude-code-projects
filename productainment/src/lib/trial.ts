import { cookies } from "next/headers";
import { ARTIST_TRIAL_DAYS, TRIAL_DAYS } from "@/lib/limits";

// Set by /artist?code=... for 30-Day Artist clients.
export const ARTIST_COOKIE = "pt_artist_code";

export function isArtistCode(code?: string | null) {
  const real = process.env.ARTIST_TRIAL_CODE?.trim().toUpperCase();
  return !!real && !!code && code.trim().toUpperCase() === real;
}

export async function hasArtistCode() {
  return isArtistCode((await cookies()).get(ARTIST_COOKIE)?.value);
}

// Free days this artist gets when they start the full plan. 0 means their trial is used up:
// anyone who has checked out before (they have a Stripe customer) pays from day one.
export function trialDays(artist: boolean, stripeCustomerId?: string | null) {
  if (artist) return ARTIST_TRIAL_DAYS;
  return stripeCustomerId ? 0 : TRIAL_DAYS;
}

export function trialLabel(days: number) {
  return days >= ARTIST_TRIAL_DAYS ? "3 months" : `${days} days`;
}
