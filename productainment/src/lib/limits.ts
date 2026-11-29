export const PLAN_DAYS = 30;
export const PRICE_LABEL = "$12/month";

// Every new artist gets a free trial of the full plan. Stripe takes a card at the start and
// charges $12/month when the trial ends, unless they cancel first. One trial per account.
export const TRIAL_DAYS = 7;

// Clients in the 30-Day Artist program get 3 months free. They open
// /artist?code=<ARTIST_TRIAL_CODE> once, and their checkout gets the longer trial.
export const ARTIST_TRIAL_DAYS = 90;
