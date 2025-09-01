import { auth } from "@/auth";
import { NextResponse } from "next/server";

export default auth((req) => {
  const { pathname } = req.nextUrl;
  
  // Public routes that don't require authentication
  const publicRoutes = ["/login", "/api/auth"];
  
  // Check if the current route is public
  const isPublicRoute = publicRoutes.some(route => pathname.startsWith(route));
  
  if (!req.auth && !isPublicRoute) {
    // Redirect to login if not authenticated and not on a public route
    const loginUrl = new URL("/login", req.url);
    return NextResponse.redirect(loginUrl);
  }
  
  if (req.auth && pathname === "/login") {
    // Redirect to home if authenticated and trying to access login
    const homeUrl = new URL("/", req.url);
    return NextResponse.redirect(homeUrl);
  }
  
  return NextResponse.next();
});

export const config = {
  matcher: [
    /*
     * Match all request paths except for the ones starting with:
     * - _next/static (static files)
     * - _next/image (image optimization files)
     * - favicon.ico (favicon file)
     * - public files (public folder)
     */
    "/((?!_next/static|_next/image|favicon.ico|.*\\.(?:svg|png|jpg|jpeg|gif|webp)$).*)",
  ],
};
