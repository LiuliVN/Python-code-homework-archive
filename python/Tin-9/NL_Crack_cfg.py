import base64
import json
import os
import msgpack


def decode_msgpack_value(val):
    """Đệ quy xử lý các kiểu dữ liệu byte/dict/list từ MessagePack sang Python Native."""
    if isinstance(val, bytes):
        try:
            return val.decode("utf-8")
        except UnicodeDecodeError:
            return str(val)
    elif isinstance(val, dict):
        return {
            decode_msgpack_value(k): decode_msgpack_value(v)
            for k, v in val.items()
        }
    elif isinstance(val, list):
        return [decode_msgpack_value(x) for x in val]
    return val


def parse_config_from_file(file_path: str):
    """Đọc file .txt -> Decode Base64 -> Unpack MsgPack."""
    if not os.path.exists(file_path):
        return False, f"Không tìm thấy file '{file_path}'! Mày hãy tạo file này và dán config vào."

    try:
        # Đọc dữ liệu từ file txt
        with open(file_path, "r", encoding="utf-8") as f:
            encoded_b64 = f.read().strip()

        if not encoded_b64:
            return False, f"File '{file_path}' đang bị rỗng!"

        # Decode Base64 & MessagePack
        raw_bytes = base64.b64decode(encoded_b64)
        raw_data = msgpack.unpackb(raw_bytes, raw=False)
        cleaned_data = decode_msgpack_value(raw_data)

        return True, cleaned_data

    except Exception as e:
        return False, f"Lỗi xử lý file hoặc giải mã: {str(e)}"


# === THỰC THI ===
if __name__ == "__main__":
    print("=== NEVERLOSE MSGPACK DECODER (TXT FILE READ) ===")
    
    # Tên file txt cần đọc
    TXT_FILE_NAME = "config.txt"

    success, result = parse_config_from_file(TXT_FILE_NAME)

    if success:
        print(f"\n[+] Giải mã thành công từ file '{TXT_FILE_NAME}'! Cấu trúc Config:")
        
        # In ra màn hình Terminal
        json_output = json.dumps(result, indent=4, ensure_ascii=False)
        print(json_output)

        # Ghi luôn kết quả JSON ra file output.json cho mày dễ đọc
        with open("output.json", "w", encoding="utf-8") as out_file:
            out_file.write(json_output)
        print("\n[+] Đã xuất kết quả dạng JSON đẹp đẽ ra file 'output.json'!")
    else:
        print(f"\n[-] {result}")