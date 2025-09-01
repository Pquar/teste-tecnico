"use client";

import { useSession } from "next-auth/react";
import Link from "next/link";
import { useEffect, useState } from "react";
import { Header, Button } from "@/components/ui";
import {
  PageContainer,
  CenterContainer,
  ContentContainer,
  Title,
  Description,
  MainContainer,
  Card,
  CardTitle,
  UserInfo,
  UserInfoTitle,
  UserInfoText,
  ButtonContainer,
  LoadingText
} from "./page.styles";

export default function Home() {
  const { data: session, status } = useSession();
  const [isClient, setIsClient] = useState(false);

  useEffect(() => {
    setIsClient(true);
  }, []);

  // Evita problemas de hidratação mostrando um loading até o cliente estar pronto
  if (!isClient) {
    return (
      <PageContainer>
        <Header title="Revenue Cycle" />
        <CenterContainer>
          <LoadingText>Carregando...</LoadingText>
        </CenterContainer>
      </PageContainer>
    );
  }

  if (status === "loading") {
    return (
      <PageContainer>
        <Header title="Revenue Cycle" />
        <CenterContainer>
          <LoadingText>Carregando...</LoadingText>
        </CenterContainer>
      </PageContainer>
    );
  }

  if (!session) {
    return (
      <PageContainer>
        <Header title="Revenue Cycle" />
        <CenterContainer>
          <ContentContainer>
            <Title>Bem-vindo ao Sistema</Title>
            <Description>Faça login para acessar o sistema.</Description>
            <Link href="/login">
              <Button variant="primary">
                Fazer Login
              </Button>
            </Link>
          </ContentContainer>
        </CenterContainer>
      </PageContainer>
    );
  }

  return (
    <PageContainer>
      <Header 
        title="Revenue Cycle"
        subtitle="Sistema de Gestão"
      />
      
      <MainContainer>
        <Card>
          <CardTitle>Dashboard</CardTitle>
          
          <UserInfo>
            <UserInfoTitle>Usuário</UserInfoTitle>
            <UserInfoText>Nome: {session.user?.name}</UserInfoText>
            <UserInfoText>Email: {session.user?.email}</UserInfoText>
          </UserInfo>

          <ButtonContainer>
            <Link href="/revenue-cycle">
              <Button variant="primary" style={{ width: 'auto' }}>
                Gerenciar Atendimentos
              </Button>
            </Link>
          </ButtonContainer>
        </Card>
      </MainContainer>
    </PageContainer>
  );
}
