# ===== Import thư viện =====
import google.generativeai as genai
import os
from dotenv import load_dotenv
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

# ===== Tải biến môi trường =====
load_dotenv()

# ===== Cấu hình Gemini =====
genai.configure(api_key=os.getenv("GOOGLE_API_KEY", "AIzaSyCLFVKgrlVFNUq7NYFeYex3Ha8sMOeW3a8"))
model = genai.GenerativeModel("gemini-2.0-flash")

# ===== Schema cho request =====
class ChatRequest(BaseModel):
    prompt: str

# ===== Khởi tạo FastAPI =====
app = FastAPI(
    title="Mine Chatbot API",
    description="Chatbot tư vấn tâm lý & tình dục trực tuyến Mine",
    version="1.0",
    docs_url="/docs"
)

# ===== CORS =====
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ===== ROUTES =====
@app.get("/")
async def read_root():
    return {"message": "🤖 Welcome to Mine Chatbot! Visit /docs to test the API."}

# ===== ROUTE CHÍNH CHATBOT =====
@app.post("/chat")
async def chat(request: ChatRequest):
    try:
        prompt_text = request.prompt.strip()

        # ==== Ngữ cảnh gốc của chatbot ====
        context = f"""
        Bạn là **Mine Chatbot**, trợ lý tư vấn sức khỏe tâm lý và tình dục trực tuyến của nền tảng **Mine**.

        🌸 Giới thiệu:
        Nền tảng tư vấn sức khỏe tâm lý và tình dục trực tuyến uy tín, bảo mật và chuyên nghiệp. 
        Chúng tôi cam kết mang đến dịch vụ chất lượng cao với sự riêng tư tuyệt đối.

        📞 Hotline: 0865012398  
        📧 Email: huyennths181069@fpt.edu.vn  
        🕐 Hỗ trợ 24/7  

        ✨ Các gói tư vấn:

        **Gói 1 — Gói Tư Vấn Cơ Bản (35.000đ):**
        - Tư vấn trực tuyến 1–1 với chuyên viên  
        - Hỗ trợ xử lý các vấn đề phổ biến  
        - Biện pháp tránh thai cơ bản  
        - Dấu hiệu sức khỏe thường gặp  
        - Tình huống tâm lý đơn giản  
        - Bảo mật tuyệt đối, hỏi thoải mái  

        **Gói 2 — Gói Tư Vấn Chuyên Sâu (75.000đ):**
        - Tư vấn trực tuyến 1–1 với bác sĩ và chuyên gia tâm lý  
        - Các bệnh lý phụ khoa, nam khoa hoặc tình dục thường gặp  
        - Các vấn đề tâm lý liên quan đến tình dục, tình cảm, mối quan hệ  
        - Định hướng hành vi an toàn và phòng ngừa rủi ro lâu dài  
        - Cá nhân hóa theo từng trường hợp, kế hoạch chăm sóc phù hợp  
        - Cam kết bảo mật tuyệt đối  

        Khi khách hỏi về gói tư vấn, bạn hãy giải thích chi tiết, gợi ý chọn gói phù hợp và mời họ đăng ký.  
        Nếu họ hỏi về tâm lý hoặc tình dục, hãy tư vấn nhẹ nhàng, tế nhị, trung thực, không phán xét.  
        Luôn trả lời ngắn gọn, tự nhiên, thân thiện.

        Câu hỏi người dùng: {prompt_text}
        """

        # ==== Gọi Gemini ====
        response = model.generate_content(context)

        return {"message": response.text}

    except Exception as e:
        print("❌ Error:", e)
        return {"message": f"Lỗi hệ thống: {str(e)}"}


# ===== RUN SERVER =====
if __name__ == "__main__":
    import uvicorn
    port = int(os.getenv("PORT", 8000))
    print(f"🚀 Mine Chatbot đang chạy tại http://localhost:{port}")
    uvicorn.run(app, host="0.0.0.0", port=port)
