"use client";
import axios from "axios";
import { useAuthStore } from "@/lib/store";

const API_URL = process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000";

const api = axios.create({ baseURL: API_URL });

api.interceptors.request.use((config) => {
  const token = useAuthStore.getState().token;
  if (token) config.headers.Authorization = `Bearer ${token}`;
  return config;
});

api.interceptors.response.use(
  (response) => response,
  (error) => {
    if (error.response?.status === 401) {
      useAuthStore.getState().setToken(null);
      useAuthStore.getState().setUser(null);
      window.location.href = "/";
    }
    return Promise.reject(error);
  }
);

export interface ChatMessage {
  role: "user" | "assistant";
  content: string;
}

export interface ChatRequest {
  message: string;
  conversation_id?: string;
}

export interface ChatResponse {
  response: string;
  conversation_id: string;
  actions?: Array<{ type: string; result: Record<string, unknown> }>;
}

export const chatApi = {
  async sendMessage(req: ChatRequest): Promise<ChatResponse> {
    const { data } = await api.post("/api/chat", req);
    return data;
  },
};
