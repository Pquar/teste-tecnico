import NextAuth from "next-auth";
import { ZodError } from "zod";
import Credentials from "next-auth/providers/credentials";
import { signInSchema } from "./lib/zod";
import type { User } from "next-auth";
import {
  postUserAuth,
  getUserProfile,
} from "./app/api/revenue-cycle/getUserFromBackend";

export const { handlers, auth } = NextAuth({
  providers: [
    Credentials({
      // You can specify which fields should be submitted, by adding keys to the `credentials` object.
      // e.g. domain, username, password, 2FA token, etc.
      credentials: {
        email: {},
        password: {},
      },
      authorize: async (credentials): Promise<User | null> => {

        try {
          const { email, password } = await signInSchema.parseAsync(
            credentials
          );

          const loginResult = await postUserAuth(email, password);

          if (!loginResult || "detail" in loginResult) {
            throw new Error("Invalid credentials.");
          }

          const userProfile = await getUserProfile(loginResult.access_token);

          if (!userProfile) {
            throw new Error("Failed to get user profile.");
          }

          const userWithToken: User = {
            id: userProfile.id,
            name: userProfile.nome,
            email: userProfile.email,
            accessToken: loginResult.access_token,
          };

          return userWithToken;
        } catch (error) {
          if (error instanceof ZodError) {
            console.error(error);
            return null;
          }
          console.error(error);
          return null;
        }
      },
    }),
  ],
  pages: {
    signIn: "/login",
  },
  session: {
    strategy: "jwt",
    maxAge: 30 * 60, // 30 minutes (same as backend token expiry)
  },
  cookies: {
    sessionToken: {
      name: "next-auth.session-token",
      options: {
        httpOnly: true,
        sameSite: "lax",
        path: "/",
        secure: false, // Set to false for development
        maxAge: 30 * 60, // 30 minutes
      },
    },
  },
  callbacks: {
    jwt({ token, user }) {
      if (user) {
        token.id = user.id;
        token.accessToken = user.accessToken;
      }
      return token;
    },
    session({ session, token }) {
      if (
        token &&
        typeof token.id === "string" &&
        typeof token.accessToken === "string"
      ) {
        session.user.id = token.id;
        session.accessToken = token.accessToken;
      }
      return session;
    },
  },
  trustHost: true,
  useSecureCookies: false,
  debug: process.env.NODE_ENV === "development",
});
