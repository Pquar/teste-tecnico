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

export const FormContainer = styled.div`
  max-width: 28rem;
  width: 100%;
`;

export const Title = styled.h2`
  text-align: center;
  font-size: 1.5rem;
  font-weight: bold;
  color: #111827;
  margin-bottom: 2rem;
`;

export const Form = styled.form`
  display: flex;
  flex-direction: column;
  gap: 1rem;
`;

export const ErrorMessage = styled.p`
  font-size: 0.875rem;
  color: #dc2626;
  text-align: center;
`;

export const TestInfo = styled.div`
  text-align: center;
  
  p {
    font-size: 0.875rem;
    color: #6b7280;
    margin: 0;
  }
`;
