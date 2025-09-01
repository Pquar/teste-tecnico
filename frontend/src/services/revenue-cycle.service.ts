import { RevenueCycle, CreateRevenueCycleDTO, UpdateRevenueCycleDTO } from "@/types/revenue-cycle";

const API_BASE_URL = process.env.NEXT_PUBLIC_API_URL;

export class RevenueCycleService {
  static async getAll(token: string, page: number = 1, limit: number = 10, search?: string): Promise<{
    data: RevenueCycle[];
    total: number;
    page: number;
    limit: number;
  }> {
    try {
      let url = `${API_BASE_URL}/api/v1/revenue-cycles?page=${page}&limit=${limit}`;
      if (search) {
        url += `&search=${encodeURIComponent(search)}`;
      }

      const response = await fetch(url, {
        method: "GET",
        headers: {
          "Authorization": `Bearer ${token}`,
          "Content-Type": "application/json",
        },
      });

      if (!response.ok) {
        throw new Error(`Erro ${response.status}: ${response.statusText}`);
      }

      const result = await response.json();
      
      // Transformar a resposta da API para o formato esperado pelo frontend
      return {
        data: result.items || [],
        total: result.total || 0,
        page: result.page || page,
        limit: result.size || limit
      };
    } catch (error) {
      console.error("Erro ao buscar dados:", error);
      throw error;
    }
  }

  static async getById(token: string, id: number): Promise<RevenueCycle> {
    try {
      const response = await fetch(`${API_BASE_URL}/api/v1/revenue-cycles/${id}`, {
        method: "GET",
        headers: {
          "Authorization": `Bearer ${token}`,
          "Content-Type": "application/json",
        },
      });

      if (!response.ok) {
        throw new Error(`Erro ${response.status}: ${response.statusText}`);
      }

      return await response.json();
    } catch (error) {
      console.error("Erro ao buscar registro:", error);
      throw error;
    }
  }

  static async create(token: string, data: CreateRevenueCycleDTO): Promise<RevenueCycle> {
    try {
      const response = await fetch(`${API_BASE_URL}/api/v1/revenue-cycles`, {
        method: "POST",
        headers: {
          "Authorization": `Bearer ${token}`,
          "Content-Type": "application/json",
        },
        body: JSON.stringify(data),
      });

      if (!response.ok) {
        throw new Error(`Erro ${response.status}: ${response.statusText}`);
      }

      return await response.json();
    } catch (error) {
      console.error("Erro ao criar registro:", error);
      throw error;
    }
  }

  static async update(token: string, id: number, data: Partial<UpdateRevenueCycleDTO>): Promise<RevenueCycle> {
    try {
      const response = await fetch(`${API_BASE_URL}/api/v1/revenue-cycles/${id}`, {
        method: "PUT",
        headers: {
          "Authorization": `Bearer ${token}`,
          "Content-Type": "application/json",
        },
        body: JSON.stringify(data),
      });

      if (!response.ok) {
        throw new Error(`Erro ${response.status}: ${response.statusText}`);
      }

      return await response.json();
    } catch (error) {
      console.error("Erro ao atualizar registro:", error);
      throw error;
    }
  }

  static async delete(token: string, id: number): Promise<void> {
    try {
      const response = await fetch(`${API_BASE_URL}/api/v1/revenue-cycles/${id}`, {
        method: "DELETE",
        headers: {
          "Authorization": `Bearer ${token}`,
          "Content-Type": "application/json",
        },
      });

      if (!response.ok) {
        throw new Error(`Erro ${response.status}: ${response.statusText}`);
      }
    } catch (error) {
      console.error("Erro ao deletar registro:", error);
      throw error;
    }
  }
}
