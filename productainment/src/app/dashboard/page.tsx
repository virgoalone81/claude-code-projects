import Link from "next/link";
import { redirect } from "next/navigation";
import { signOut } from "@/app/actions";
import { Streak } from "@/components/Streak";
import { StartPlan } from "@/components/StartPlan";
import { requireUser } from "@/lib/supabase/server";
import { hasArtistCode, trialDays } from "@/lib/trial";

export default async function Dashboard({ searchParams }: PageProps<"/dashboard">) {
  const { supabase, user } = await requireUser();
  if (!user) redirect("/login");

  const [{ data: profile }, { data: songs }, { data: completions }, artist] = await Promise.all([
    supabase.from("profiles").select("is_pro, stripe_customer_id").eq("id", user.id).single(),
    supabase.from("songs").select("id, title, genre, release_date").order("created_at", { ascending: false }),
    supabase.from("completions").select("song_id, completed_on"),
    hasArtistCode(),
  ]);

  const isPro = profile?.is_pro ?? false;
  const canAddSong = isPro;
  const { upgraded } = await searchParams;

  return (
    <div className="space-y-8 pt-6">
      {upgraded && (
        <div className="card border-gold text-sm">
          You&apos;re in. All 30 days are unlocked.
        </div>
      )}

      <Streak dates={(completions ?? []).map((c) => c.completed_on)} />

      <section className="space-y-4">
        <div className="flex items-center justify-between">
          <h1 className="text-2xl font-bold">My songs</h1>
          {canAddSong && (
            <Link href="/songs/new" className="btn">
              Add a song
            </Link>
          )}
        </div>

        {!songs?.length && (
          <div className="card text-muted">
            {canAddSong
              ? "Add your first song to get your 30-day plan."
              : "Start your plan below, then add your first song."}
          </div>
        )}

        {songs?.map((song) => {
          const done = completions?.filter((c) => c.song_id === song.id).length ?? 0;
          return (
            <Link key={song.id} href={`/songs/${song.id}`} className="card block transition hover:border-gold">
              <div className="flex items-center justify-between gap-4">
                <div>
                  <div className="text-lg font-semibold">{song.title}</div>
                  <div className="text-sm text-muted">
                    {song.genre} · releases {song.release_date}
                  </div>
                </div>
                <div className="text-right text-sm text-muted tabular-nums">{done}/30 posted</div>
              </div>
            </Link>
          );
        })}
      </section>

      <section className="card space-y-3">
        {isPro ? (
          <>
            <h2 className="font-semibold">Full plan</h2>
            <p className="text-sm text-muted">Unlimited songs and all 30 days.</p>
            <form action="/api/stripe/portal" method="post">
              <button className="btn-ghost">Manage billing</button>
            </form>
          </>
        ) : (
          <StartPlan days={trialDays(artist, profile?.stripe_customer_id)} />
        )}
      </section>

      <form action={signOut}>
        <button className="text-sm text-muted underline">Log out</button>
      </form>
    </div>
  );
}
