"use client";

import React, { useState, useEffect } from "react";
import styled from "styled-components";
import Link from "next/link";
import { signOut } from "next-auth/react";
import Button from "./Button";

const HeaderContainer = styled.header`
  background-color: white;
  border-bottom: 1px solid #e5e7eb;
  padding: 1rem;
`;

const HeaderContent = styled.div`
  max-width: 1200px;
  margin: 0 auto;
  display: flex;
  justify-content: space-between;
  align-items: center;
`;

const TitleSection = styled.div`
  flex: 1;
`;

const TitleLink = styled(Link)`
  text-decoration: none;
  color: inherit;
  cursor: pointer;
  
  &:hover {
    opacity: 0.8;
    transition: opacity 0.2s ease;
  }
`;

const Title = styled.h1`
  font-size: 1.5rem;
  font-weight: bold;
  color: #111827;
  margin: 0;
  transition: color 0.2s ease;
  
  ${TitleLink}:hover & {
    color: #2563eb;
  }
`;

const Subtitle = styled.p`
  color: #6b7280;
  margin: 0.25rem 0 0 0;
`;

const ActionsSection = styled.div`
  display: flex;
  align-items: center;
  gap: 1rem;
`;

interface HeaderProps {
  title: string;
  subtitle?: string;
  style?: React.CSSProperties;
  className?: string;
  showLogout?: boolean;
}

const Header: React.FC<HeaderProps> = ({
  title,
  subtitle,
  style,
  className,
  showLogout = true
}) => {
  const [isClient, setIsClient] = useState(false);

  useEffect(() => {
    setIsClient(true);
  }, []);

  const handleLogout = async () => {
    try {
      await signOut({ 
        callbackUrl: '/login',
        redirect: true 
      });
    } catch (error) {
      console.error('Erro ao fazer logout:', error);
    }
  };

  return (
    <HeaderContainer style={style} className={className}>
      <HeaderContent>
        <TitleSection>
          <TitleLink href="/">
            <Title>{title}</Title>
          </TitleLink>
          {subtitle && <Subtitle>{subtitle}</Subtitle>}
        </TitleSection>
        
        {showLogout && isClient && (
          <ActionsSection>
            <Button 
              variant="primary" 
              onClick={handleLogout}
              type="button"
            >
              Sair
            </Button>
          </ActionsSection>
        )}
      </HeaderContent>
    </HeaderContainer>
  );
};

export default Header;
