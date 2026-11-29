import { redirect } from "next/navigation";
import { StartPlan } from "@/components/StartPlan";
import { requireUser } from "@/lib/supabase/server";
import { hasArtistCode, trialDays } from "@/lib/trial";
import { SongForm } from "./SongForm";

// Writing a 30-day plan takes about a minute.
export const maxDuration = 300;

export default async function NewSongPage() {
  const { supabase, user } = await requireUser();
  if (!user) redirect("/login");

  const [{ data: profile }, artist] = await Promise.all([
    supabase.from("profiles").select("is_pro, stripe_customer_id").eq("id", user.id).single(),
    hasArtistCode(),
  ]);

  if (!profile?.is_pro) {
    return (
      <div className="card mx-auto mt-10 max-w-lg space-y-4 border-gold">
        <StartPlan days={trialDays(artist, profile?.stripe_customer_id)} />
      </div>
    );
  }

  return (
    <div className="space-y-6 pt-6">
      <div className="space-y-2">
        <h1 className="text-3xl font-bold">Tell me about your song</h1>
        <p className="text-muted">Answer in your own words. The more honest you are, the better your plan.</p>
      </div>
      <SongForm />
    </div>
  );
}
