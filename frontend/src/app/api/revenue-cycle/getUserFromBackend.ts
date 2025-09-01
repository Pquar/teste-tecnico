import { AuthLoginDTO, AuthErrorDTO } from "./dto/auth.dto";

const postUserAuth = async (
  email: string,
  password: string
): Promise<AuthLoginDTO | AuthErrorDTO | null> => {
  try {
    const url_api = process.env.NEXT_PUBLIC_INTERNAL_API_URL + "/api/v1/auth/login";

    const requestBody = { email, senha: password };

    const response = await fetch(url_api, {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify(requestBody),
    });

    const data = await response.json();

    if (!response.ok) {
      return data as AuthErrorDTO;
    }

    return data as AuthLoginDTO;
  } catch (error) {
    console.error(error);
    return {
      detail: "Erro de conexão com o servidor"
    } as AuthErrorDTO;
  }
};

const getUserProfile = async (token: string) => {
  try {
    const url_api = process.env.NEXT_PUBLIC_INTERNAL_API_URL + "/api/v1/auth/me";

    const response = await fetch(url_api, {
      method: "GET",
      headers: {
        "Authorization": `Bearer ${token}`,
        "Content-Type": "application/json",
      },
    });

    if (!response.ok) {
      throw new Error("Falha ao obter perfil do usuário");
    }

    return await response.json();
  } catch (error) {
    console.error("Erro ao obter perfil:", error);
    return null;
  }
};

export { postUserAuth, getUserProfile };
