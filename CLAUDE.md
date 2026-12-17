# Vanbanchuan

Phần mềm chuẩn hóa thể thức văn bản hành chính theo Nghị định 30/2020/NĐ-CP (file .docx).

## Lệnh
- Cài: `pip install -r requirements.txt`
- Test: `pytest -q`

## Cấu trúc
- `src/vanbanchuan/` mã nguồn (mỗi quy tắc thể thức một module nhỏ)
- `tests/` test pytest, file mẫu nhỏ trong `tests/mau/`

## Quy ước
- Python 3.11+, thư viện `python-docx`.
- Tên hàm/biến tiếng Việt không dấu, chú thích tiếng Việt.
- Mỗi file dưới 300 dòng; thêm quy tắc mới thì thêm test.
- Không đọc `.venv/`, `build/`, `dist/`, `output/`.
- Trả lời ngắn gọn, chỉ đưa phần code thay đổi.
