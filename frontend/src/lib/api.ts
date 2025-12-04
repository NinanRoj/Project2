// src/lib/api.ts
import axios from "axios";

const api = axios.create({
  baseURL: process.env.NEXT_PUBLIC_API_BASE || "http://localhost:8000",
  withCredentials: true,
});

// ดัก session หมดอายุทุกหน้า
api.interceptors.response.use(
  (response) => response,
  (error) => {
    if (error.response?.status === 401) {
      alert("Session หมดอายุ กรุณาเข้าสู่ระบบใหม่");
      window.location.href = "/login";
    }
    return Promise.reject(error);
  }
);

// ⬅️ จุดสำคัญที่สุด: export instance ตรง ๆ
export default api;
