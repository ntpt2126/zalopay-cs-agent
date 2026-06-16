# ZaloPay CS Knowledge Base QA Agent

> **GreenNode Claw-a-thon 2026** | Team: [Tên team]

## Mô tả Use Case (100–200 chữ — dùng để nộp bài)

ZaloPay CS Agent là trợ lý ảo hỗ trợ nhân viên Customer Service của ví điện tử ZaloPay. Thay vì phải tra cứu thủ công hàng trăm trang tài liệu policy và FAQ nội bộ, nhân viên CS chỉ cần nhập câu hỏi của khách — agent sẽ tự động tìm kiếm trong knowledge base và trả về câu trả lời chính xác kèm nguồn tham chiếu (tên tài liệu, mục FAQ), đồng thời soạn sẵn bản draft email/chat bằng tiếng Việt đúng tone ZaloPay để nhân viên có thể copy-paste gửi ngay cho khách. Agent giúp giảm thời gian xử lý mỗi ticket từ 5–10 phút xuống dưới 1 phút, hạn chế sai sót thông tin trong các câu trả lời lặp đi lặp lại, và đảm bảo toàn bộ nhân viên CS — kể cả người mới — đều có thể xử lý yêu cầu khách hàng nhất quán và chuyên nghiệp.

---

## Cấu trúc thư mục

```
zalopay-cs-agent/
├── main.py              # Agent chính (FastAPI + OpenAI-compatible API)
├── system_prompt.md     # System prompt định nghĩa vai trò agent
├── knowledge_base.md    # Knowledge base: FAQ, policy, SOP
├── requirements.txt     # Python dependencies
├── Dockerfile           # Docker build config
├── .env.example         # Mẫu file cấu hình (copy thành .env)
└── README.md            # File này
```

## Chạy local (test nhanh)

```bash
# 1. Clone repo
git clone https://github.com/[your-username]/zalopay-cs-agent
cd zalopay-cs-agent

# 2. Tạo file .env
cp .env.example .env
# Mở .env và điền GREENNODE_API_KEY

# 3. Cài dependencies
pip install -r requirements.txt

# 4. Chạy
python main.py

# 5. Mở browser: http://localhost:8000
```

## Deploy trên GreenNode AgentBase

```bash
# Sau khi đã import bộ skill AgentBase vào folder này
# Chạy bộ skill để deploy lên cloud
```

## Tech Stack
- **Backend:** Python + FastAPI
- **LLM:** GreenNode MaaS (OpenAI-compatible API)
- **RAG:** Simple full-context retrieval (knowledge base as context)
- **Frontend:** Vanilla HTML/CSS/JS (single file, no framework)
- **Deploy:** Docker + GreenNode AgentBase
