"use client";
import { useEffect } from "react";
import { useRouter } from "next/navigation";
import { useAuthStore } from "@/lib/store";

export default function Home() {
  const router = useRouter();
  const { isAuthenticated } = useAuthStore();

  useEffect(() => {
    if (isAuthenticated) router.push("/chat");
  }, [isAuthenticated, router]);

  const handleSignIn = () => {
    const token = prompt("Enter demo token:") || "demo-token";
    useAuthStore.getState().setUser({ id: "demo-user-1", email: "demo@example.com", name: "Demo User" });
    useAuthStore.getState().setToken(token);
    router.push("/chat");
  };

  return (
    <main className="min-h-screen flex flex-col items-center justify-center bg-gradient-to-b from-blue-50 to-white">
      <div className="max-w-md w-full px-6 py-12 text-center">
        <h1 className="text-4xl font-bold text-gray-900 mb-4">Todo Chatbot</h1>
        <p className="text-lg text-gray-600 mb-8">Manage your tasks with natural language AI</p>
        <button onClick={handleSignIn} className="w-full bg-blue-600 text-white py-3 px-6 rounded-lg font-medium hover:bg-blue-700 transition-colors">
          Start Chatting
        </button>
      </div>
    </main>
  );
}
