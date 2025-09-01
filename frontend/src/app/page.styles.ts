import styled from "styled-components";

export const PageContainer = styled.div`
  min-height: 100vh;
  background-color: #f9fafb;
`;

export const CenterContainer = styled.div`
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 3rem 1rem;
`;

export const ContentContainer = styled.div`
  max-width: 28rem;
  width: 100%;
  text-align: center;
`;

export const Title = styled.h1`
  font-size: 1.5rem;
  font-weight: bold;
  color: #111827;
  margin-bottom: 1rem;
`;

export const Description = styled.p`
  color: #6b7280;
  margin-bottom: 2rem;
`;

export const MainContainer = styled.main`
  max-width: 64rem;
  margin: 0 auto;
  padding: 1.5rem;
`;

export const Card = styled.div`
  background: white;
  border-radius: 0.5rem;
  box-shadow: 0 1px 3px rgba(0, 0, 0, 0.1);
  padding: 1.5rem;
`;

export const CardTitle = styled.h2`
  font-size: 1.25rem;
  font-weight: bold;
  color: #111827;
  margin-bottom: 1rem;
`;

export const UserInfo = styled.div`
  background-color: #dbeafe;
  padding: 1rem;
  border-radius: 0.375rem;
  margin-bottom: 1rem;
`;

export const UserInfoTitle = styled.h3`
  font-weight: 600;
  color: #1e3a8a;
  margin: 0 0 0.5rem 0;
`;

export const UserInfoText = styled.p`
  color: #1e40af;
  margin: 0.25rem 0;
`;

export const ButtonContainer = styled.div`
  display: flex;
  gap: 1rem;
  margin-top: 1rem;
`;

export const LoadingText = styled.div`
  text-align: center;
  color: #6b7280;
  font-size: 1rem;
`;
