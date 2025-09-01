import { type DefaultSession } from "next-auth"

declare module "next-auth" {
  interface Session {
    accessToken?: string
    user: {
      id: string
      name: string
      email: string
    } & DefaultSession["user"]
  }

  interface User {
    id: string
    name: string
    email: string
    accessToken: string
  }
}

declare module "next-auth/jwt" {
  interface JWT {
    id: string
    accessToken: string
  }
}
