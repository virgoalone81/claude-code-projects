import { NextResponse, type NextRequest } from "next/server";
import { ARTIST_COOKIE, isArtistCode } from "@/lib/trial";

// 30-Day Artist clients open /artist?code=... from their welcome page. A valid code is saved
// for 6 months, so their checkout gets 3 months free. Then they log in or sign up as usual.
export async function GET(request: NextRequest) {
  const code = request.nextUrl.searchParams.get("code");
  const response = NextResponse.redirect(new URL("/dashboard", request.url));
  if (isArtistCode(code)) {
    response.cookies.set(ARTIST_COOKIE, code!.trim(), {
      httpOnly: true,
      sameSite: "lax",
      secure: process.env.NODE_ENV === "production",
      maxAge: 60 * 60 * 24 * 180,
      path: "/",
    });
  }
  return response;
}
