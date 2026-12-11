import AsyncStorage from '@react-native-async-storage/async-storage';

const API_BASE = __DEV__ ? 'http://localhost:3001/api' : 'https://api.mindmatch.app/api';

type Method = 'GET' | 'POST' | 'PUT' | 'PATCH' | 'DELETE';

interface ApiOptions {
  body?: Record<string, unknown>;
  params?: Record<string, string>;
  auth?: boolean;
}

class ApiError extends Error {
  constructor(public status: number, message: string, public data?: unknown) {
    super(message);
    this.name = 'ApiError';
  }
}

async function request<T = unknown>(method: Method, path: string, opts: ApiOptions = {}): Promise<T> {
  const { body, params, auth = true } = opts;

  let url = `${API_BASE}${path}`;
  if (params) {
    const qs = new URLSearchParams(params).toString();
    url += `?${qs}`;
  }

  const headers: Record<string, string> = { 'Content-Type': 'application/json' };
  if (auth) {
    const token = await AsyncStorage.getItem('authToken');
    if (token) headers['Authorization'] = `Bearer ${token}`;
  }

  const res = await fetch(url, {
    method,
    headers,
    body: body ? JSON.stringify(body) : undefined,
  });

  const json = await res.json().catch(() => ({}));

  if (!res.ok) {
    throw new ApiError(res.status, json.error || json.message || `Request failed (${res.status})`, json);
  }

  return json as T;
}

export const api = {
  get: <T = unknown>(path: string, params?: Record<string, string>) =>
    request<T>('GET', path, { params }),

  post: <T = unknown>(path: string, body?: Record<string, unknown>) =>
    request<T>('POST', path, { body }),

  put: <T = unknown>(path: string, body?: Record<string, unknown>) =>
    request<T>('PUT', path, { body }),

  patch: <T = unknown>(path: string, body?: Record<string, unknown>) =>
    request<T>('PATCH', path, { body }),

  delete: <T = unknown>(path: string) =>
    request<T>('DELETE', path),

  // Unauthenticated requests
  public: {
    post: <T = unknown>(path: string, body?: Record<string, unknown>) =>
      request<T>('POST', path, { body, auth: false }),
  },
};

export { ApiError };
