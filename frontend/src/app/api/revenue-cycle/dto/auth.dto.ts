export type AuthRegisterDTO = {
  nome: string;
  email: string;
  id: string;
  created_at: string;
  updated_at: string;
  token: string;
};

export type AuthLoginDTO = {
  access_token: string;
  token_type: string;
  expires_in: number;
};

export type AuthDTO = AuthRegisterDTO | AuthLoginDTO;

export type AuthErrorDTO = {
  detail: string;
};
