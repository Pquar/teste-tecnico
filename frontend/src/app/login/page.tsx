"use client";

import { signIn, getSession } from "next-auth/react";
import { useState } from "react";
import { useRouter } from "next/navigation";
import { Input, Button, Header } from "@/components/ui";
import {
  PageContainer,
  CenterContainer,
  FormContainer,
  Title,
  Form,
  ErrorMessage,
  TestInfo
} from "./page.styles";

export default function LoginPage() {
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [error, setError] = useState("");
  const [isLoading, setIsLoading] = useState(false);
  const router = useRouter();

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setIsLoading(true);
    setError("");

    try {
      const result = await signIn("credentials", {
        email,
        password,
        redirect: false,
      });

      if (result?.error) {
        setError("Credenciais inválidas");
      } else {
        const session = await getSession();
        console.log("Session:", session); //debug
        router.push("/");
      }
    } catch (err) {
      setError("Erro ao fazer login");
      console.error("Erro:", err);
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <PageContainer>
      <Header 
        title="Revenue Cycle"
        subtitle="Sistema de Gestão"
        showLogout={false}
      />
      
      <CenterContainer>
        <FormContainer>
          <Title>Entre na sua conta</Title>
          
          <Form onSubmit={handleSubmit}>
            <Input
              label="Email"
              type="email"
              value={email}
              onChange={(e) => setEmail(e.target.value)}
              required
              placeholder="Digite seu email"
            />
            
            <Input
              label="Senha"
              type="password"
              value={password}
              onChange={(e) => setPassword(e.target.value)}
              required
              placeholder="Digite sua senha"
            />

            {error && <ErrorMessage>{error}</ErrorMessage>}

            <Button
              type="submit"
              loading={isLoading}
              variant="primary"
            >
              Entrar
            </Button>
            
            <TestInfo>
              <p>
                Teste com: <strong>user@example.com</strong> / <strong>string</strong>
              </p>
            </TestInfo>
          </Form>
        </FormContainer>
      </CenterContainer>
    </PageContainer>
  );
}
