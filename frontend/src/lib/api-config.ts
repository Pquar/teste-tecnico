/**
 * Utilitário para obter a URL correta da API
 * - No servidor (SSR): usa a URL interna do Docker (backend:8000)
 * - No cliente (browser): usa localhost:8000
 */

export function getApiUrl(): string {
  // Verifica se está rodando no lado do servidor (Node.js)
  const isServer = typeof window === 'undefined';
  
  if (isServer) {
    // Server-side: usa a URL interna do Docker
    return process.env.INTERNAL_API_URL || 'http://backend:8000';
  } else {
    // Client-side: usa localhost para o browser
    return process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000';
  }
}

export function getApiEndpoint(path: string): string {
  const baseUrl = getApiUrl();
  // Remove leading slash if present to avoid double slashes
  const cleanPath = path.startsWith('/') ? path.slice(1) : path;
  return `${baseUrl}/${cleanPath}`;
}
