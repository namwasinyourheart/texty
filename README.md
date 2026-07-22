# texty

Tiện ích xử lý văn bản tiếng Việt: chuẩn hóa vị trí dấu thanh (òa/úy theo quy tắc kiểu cũ), chuyển câu sang kiểu gõ Telex, và chuyển đổi các ký tự Windows-1252 sang UTF-8.

## Cài đặt

```bash
pip install .
# hoặc chế độ editable trong thư mục dự án
pip install -e .
```

Yêu cầu Python >= 3.8.

## Sử dụng nhanh

```python
from texty import (
    normalize_tone_mark,
    normalize_word_tone_mark,
    sentence_to_telex,
    convert_windows1252_to_utf8,
)

# Chuẩn hóa vị trí dấu thanh trong câu
normalize_tone_mark("hoà khoá")  # "hòa khóa"

# Chuẩn hóa vị trí dấu thanh trong từ
normalize_word_tone_mark("toà")  # "tòa"

# Chuyển câu có dấu sang kiểu gõ Telex
sentence_to_telex("thủy tượng")  # "thuyr tuwowngj"

# Chuyển các ký tự kiểu Windows-1252 sang UTF-8
convert_windows1252_to_utf8("ào áo")
```

## API

- `normalize_tone_mark(sentence: str) -> str`
  - Chuẩn hóa vị trí dấu thanh cho toàn bộ câu theo quy tắc đặt dấu kiểu cũ (òa/úy).
- `normalize_word_tone_mark(word: str) -> str`
  - Chuẩn hóa vị trí dấu thanh cho một từ.
- `sentence_to_telex(sentence: str) -> str`
  - Chuyển câu tiếng Việt có dấu về chuỗi theo kiểu gõ Telex (ví dụ: thủy → thuyr).
- `convert_windows1252_to_utf8(text: str) -> str`
  - Thay thế các ký tự tiếng Việt bị mã hóa theo kiểu Windows-1252 về đúng ký tự UTF-8.
- `is_valid_vietnamese_word(word: str) -> bool`
  - Kiểm tra tính hợp lệ sơ bộ của từ (các nguyên âm phải liền kề).
- `are_vowels_adjacent(word: str) -> bool`
  - Kiểm tra các nguyên âm trong từ có đứng liền nhau không.
- `is_vietnamese_syllable(word: str) -> bool`
  - Kiểm tra xem từ xuất hiện trong từ vựng chữ tiếng Việt đã đăng ký.
- `load_vietnamese_syllable_vocab(path: str) -> set[str]`
  - Load định nghĩa tiếng Việt từ file (UTF-8) để thêm vào bộ từ vựng.
- `register_vietnamese_syllables(syllables: Iterable[str])`
  - Đăng ký thêm danh sách chuỗi làm từ tiếng Việt.
- `is_english_word(word: str) -> bool`
  - Tra cứu tư liệu từ vựng tiếng Anh của NLTK (yêu cầu cài `nltk` và tải corpus `words`).

## Ghi chú

- Logic đặt dấu dựa trên quy tắc truyền thống (Wikipedia). Hàm chưa xử lý đầy đủ mọi ngoại lệ ngữ âm, nhưng phù hợp cho hầu hết trường hợp phổ biến.
- Mặc định không thay đổi hoa/thường ngoài phạm vi vị trí dấu.
- `texty.settings` có thể dùng để định vị file từ vựng (TEXTY_VIETNAMESE_SYLLABLE_VOCAB_PATH). Nếu đường dẫn không tồn tại thì kho từ được khởi tạo lười. Reload bằng `load_vietnamese_syllable_vocab` sau khi cài file.

## Phát triển

- Đóng góp: PRs/Issues được chào đón.
- Kiểm thử: sẽ bổ sung test (pytest) trong các phiên bản tiếp theo.

## Giấy phép

MIT License.
