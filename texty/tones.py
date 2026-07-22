# https://gist.github.com/enamoria/e11edd8ec32863e2d83652f120c450c6

"""
  Copyright @ nguyenvanhieu.vn
  Thằng code python này không giữ được lower/upper case
  Sẽ update khi rảnh
 """
import re
import requests

def call_api(data, url, method, timeout=3):
    """Call an API endpoint with form-urlencoded data."""
    headers = {
        'content-type': "application/x-www-form-urlencoded",
        'cache-control': "no-cache",
        'postman-token': "6a410524-a8e2-79c7-bd9d-53e4b68c84c7"
    }
    response = requests.request(method, url, data=data, headers=headers, timeout=timeout)
    return response


uniChars = "àáảãạâầấẩẫậăằắẳẵặèéẻẽẹêềếểễệđìíỉĩịòóỏõọôồốổỗộơờớởỡợùúủũụưừứửữựỳýỷỹỵÀÁẢÃẠÂẦẤẨẪẬĂẰẮẲẴẶÈÉẺẼẸÊỀẾỂỄỆĐÌÍỈĨỊÒÓỎÕỌÔỒỐỔỖỘƠỜỚỞỠỢÙÚỦŨỤƯỪỨỬỮỰỲÝỶỸỴÂĂĐÔƠƯ"
unsignChars = "aaaaaaaaaaaaaaaaaeeeeeeeeeeediiiiiooooooooooooooooouuuuuuuuuuuyyyyyAAAAAAAAAAAAAAAAAEEEEEEEEEEEDIIIOOOOOOOOOOOOOOOOOOOUUUUUUUUUUUYYYYYAADOOU"


def load_char_map():
    """Load mapping from Windows-1252 encoded Vietnamese characters to UTF-8."""
    dic = {}
    char1252 = 'à|á|ả|ã|ạ|ầ|ấ|ẩ|ẫ|ậ|ằ|ắ|ẳ|ẵ|ặ|è|é|ẻ|ẽ|ẹ|ề|ế|ể|ễ|ệ|ì|í|ỉ|ĩ|ị|ò|ó|ỏ|õ|ọ|ồ|ố|ổ|ỗ|ộ|ờ|ớ|ở|ỡ|ợ|ù|ú|ủ|ũ|ụ|ừ|ứ|ử|ữ|ự|ỳ|ý|ỷ|ỹ|ỵ|À|Á|Ả|Ã|Ạ|Ầ|Ấ|Ẩ|Ẫ|Ậ|Ằ|Ắ|Ẳ|Ẵ|Ặ|È|É|Ẻ|Ẽ|Ẹ|Ề|Ế|Ể|Ễ|Ệ|Ì|Í|Ỉ|Ĩ|Ị|Ò|Ó|Ỏ|Õ|Ọ|Ồ|Ố|Ổ|Ỗ|Ộ|Ờ|Ớ|Ở|Ỡ|Ợ|Ù|Ú|Ủ|Ũ|Ụ|Ừ|Ứ|Ử|Ữ|Ự|Ỳ|Ý|Ỷ|Ỹ|Ỵ'.split(
        '|')
    charutf8 = "à|á|ả|ã|ạ|ầ|ấ|ẩ|ẫ|ậ|ằ|ắ|ẳ|ẵ|ặ|è|é|ẻ|ẽ|ẹ|ề|ế|ể|ễ|ệ|ì|í|ỉ|ĩ|ị|ò|ó|ỏ|õ|ọ|ồ|ố|ổ|ỗ|ộ|ờ|ớ|ở|ỡ|ợ|ù|ú|ủ|ũ|ụ|ừ|ứ|ử|ữ|ự|ỳ|ý|ỷ|ỹ|ỵ|À|Á|Ả|Ã|Ạ|Ầ|Ấ|Ẩ|Ẫ|Ậ|Ằ|Ắ|Ẳ|Ẵ|Ặ|È|É|Ẻ|Ẽ|Ẹ|Ề|Ế|Ể|Ễ|Ệ|Ì|Í|Ỉ|Ĩ|Ị|Ò|Ó|Ỏ|Õ|Ọ|Ồ|Ố|Ổ|Ỗ|Ộ|Ờ|Ớ|Ở|Ỡ|Ợ|Ù|Ú|Ủ|Ũ|Ụ|Ừ|Ứ|Ử|Ữ|Ự|Ỳ|Ý|Ỷ|Ỹ|Ỵ".split(
        '|')
    for i in range(len(char1252)):
        dic[char1252[i]] = charutf8[i]
    return dic


char_map = load_char_map()


def convert_windows1252_to_utf8(txt):
    """Convert Windows-1252 encoded Vietnamese text to UTF-8."""
    return re.sub(
        r'à|á|ả|ã|ạ|ầ|ấ|ẩ|ẫ|ậ|ằ|ắ|ẳ|ẵ|ặ|è|é|ẻ|ẽ|ẹ|ề|ế|ể|ễ|ệ|ì|í|ỉ|ĩ|ị|ò|ó|ỏ|õ|ọ|ồ|ố|ổ|ỗ|ộ|ờ|ớ|ở|ỡ|ợ|ù|ú|ủ|ũ|ụ|ừ|ứ|ử|ữ|ự|ỳ|ý|ỷ|ỹ|ỵ|À|Á|Ả|Ã|Ạ|Ầ|Ấ|Ẩ|Ẫ|Ậ|Ằ|Ắ|Ẳ|Ẵ|Ặ|È|É|Ẻ|Ẽ|Ẹ|Ề|Ế|Ể|Ễ|Ệ|Ì|Í|Ỉ|Ĩ|Ị|Ò|Ó|Ỏ|Õ|Ọ|Ồ|Ố|Ổ|Ỗ|Ộ|Ờ|Ớ|Ở|Ỡ|Ợ|Ù|Ú|Ủ|Ũ|Ụ|Ừ|Ứ|Ử|Ữ|Ự|Ỳ|Ý|Ỷ|Ỹ|Ỵ',
        lambda x: char_map[x.group()], txt)


"""
    Start section: Chuyển câu văn về kiểu gõ telex khi không bật Unikey
    Ví dụ: thủy = thuyr, tượng = tuwowngj
"""
VOWEL_TABLE = [['a', 'à', 'á', 'ả', 'ã', 'ạ', 'a'],
               ['ă', 'ằ', 'ắ', 'ẳ', 'ẵ', 'ặ', 'aw'],
               ['â', 'ầ', 'ấ', 'ẩ', 'ẫ', 'ậ', 'aa'],
               ['e', 'è', 'é', 'ẻ', 'ẽ', 'ẹ', 'e'],
               ['ê', 'ề', 'ế', 'ể', 'ễ', 'ệ', 'ee'],
               ['i', 'ì', 'í', 'ỉ', 'ĩ', 'ị', 'i'],
               ['o', 'ò', 'ó', 'ỏ', 'õ', 'ọ', 'o'],
               ['ô', 'ồ', 'ố', 'ổ', 'ỗ', 'ộ', 'oo'],
               ['ơ', 'ờ', 'ớ', 'ở', 'ỡ', 'ợ', 'ow'],
               ['u', 'ù', 'ú', 'ủ', 'ũ', 'ụ', 'u'],
               ['ư', 'ừ', 'ứ', 'ử', 'ữ', 'ự', 'uw'],
               ['y', 'ỳ', 'ý', 'ỷ', 'ỹ', 'ỵ', 'y']]
TELEX_TONE_SUFFIX = ['', 'f', 's', 'r', 'x', 'j']

VOWEL_INDEX_MAP = {}

for i in range(len(VOWEL_TABLE)):
    for j in range(len(VOWEL_TABLE[i]) - 1):
        VOWEL_INDEX_MAP[VOWEL_TABLE[i][j]] = (i, j)


def word_to_telex(word):
    """Convert a Vietnamese word with diacritics to Telex typing style."""
    tone_index = 0
    new_word = ''
    for char in word:
        x, y = VOWEL_INDEX_MAP.get(char, (-1, -1))
        if x == -1:
            new_word += char
            continue
        if y != 0:
            tone_index = y
        new_word += VOWEL_TABLE[x][-1]
    new_word += TELEX_TONE_SUFFIX[tone_index]
    return new_word


def sentence_to_telex(sentence):
    """Convert a Vietnamese sentence with diacritics to Telex typing style."""
    """
    Chuyển câu tiếng việt có dấu về kiểu gõ telex.
    :param sentence:
    :return:
    """
    words = sentence.split()
    for index, word in enumerate(words):
        words[index] = word_to_telex(word)
    return ' '.join(words)


"""
    End section: Chuyển câu văn về kiểu gõ telex khi không bật Unikey
"""

"""
    Start section: Chuyển câu văn về cách gõ dấu kiểu cũ: dùng òa úy thay oà uý
    Xem tại đây: https://vi.wikipedia.org/wiki/Quy_t%E1%BA%AFc_%C4%91%E1%BA%B7t_d%E1%BA%A5u_thanh_trong_ch%E1%BB%AF_qu%E1%BB%91c_ng%E1%BB%AF
"""


def normalize_word_tone_mark(word):
    """Normalize the tone mark position in a Vietnamese word according to the old convention."""
    if not is_valid_vietnamese_word(word):
        return word

    chars = list(word)
    tone_index = 0
    vowel_indices = []
    is_qu_or_gi = False
    for index, char in enumerate(chars):
        x, y = VOWEL_INDEX_MAP.get(char, (-1, -1))
        if x == -1:
            continue
        elif x == 9:  # check qu
            if index != 0 and chars[index - 1] == 'q':
                chars[index] = 'u'
                is_qu_or_gi = True
        elif x == 5:  # check gi
            if index != 0 and chars[index - 1] == 'g':
                chars[index] = 'i'
                is_qu_or_gi = True
        if y != 0:
            tone_index = y
            chars[index] = VOWEL_TABLE[x][0]
        if not is_qu_or_gi or index != 1:
            vowel_indices.append(index)
    if len(vowel_indices) < 2:
        if is_qu_or_gi:
            if len(chars) == 2:
                x, y = VOWEL_INDEX_MAP.get(chars[1])
                chars[1] = VOWEL_TABLE[x][tone_index]
            else:
                x, y = VOWEL_INDEX_MAP.get(chars[2], (-1, -1))
                if x != -1:
                    chars[2] = VOWEL_TABLE[x][tone_index]
                else:
                    chars[1] = VOWEL_TABLE[5][tone_index] if chars[1] == 'i' else VOWEL_TABLE[9][tone_index]
            return ''.join(chars)
        return word

    for index in vowel_indices:
        x, y = VOWEL_INDEX_MAP[chars[index]]
        if x == 4 or x == 8:  # ê, ơ
            chars[index] = VOWEL_TABLE[x][tone_index]
            # for index2 in nguyen_am_index:
            #     if index2 != index:
            #         x, y = nguyen_am_to_ids[chars[index]]
            #         chars[index2] = bang_nguyen_am[x][0]
            return ''.join(chars)

    if len(vowel_indices) == 2:
        if vowel_indices[-1] == len(chars) - 1:
            x, y = VOWEL_INDEX_MAP[chars[vowel_indices[0]]]
            chars[vowel_indices[0]] = VOWEL_TABLE[x][tone_index]
            # x, y = nguyen_am_to_ids[chars[nguyen_am_index[1]]]
            # chars[nguyen_am_index[1]] = bang_nguyen_am[x][0]
        else:
            # x, y = nguyen_am_to_ids[chars[nguyen_am_index[0]]]
            # chars[nguyen_am_index[0]] = bang_nguyen_am[x][0]
            x, y = VOWEL_INDEX_MAP[chars[vowel_indices[1]]]
            chars[vowel_indices[1]] = VOWEL_TABLE[x][tone_index]
    else:
        # x, y = nguyen_am_to_ids[chars[nguyen_am_index[0]]]
        # chars[nguyen_am_index[0]] = bang_nguyen_am[x][0]
        x, y = VOWEL_INDEX_MAP[chars[vowel_indices[1]]]
        chars[vowel_indices[1]] = VOWEL_TABLE[x][tone_index]
        # x, y = nguyen_am_to_ids[chars[nguyen_am_index[2]]]
        # chars[nguyen_am_index[2]] = bang_nguyen_am[x][0]
    return ''.join(chars)


def is_valid_vietnamese_word(word):
    """Check if a word is a valid Vietnamese word with adjacent vowels."""
    chars = list(word)
    vowel_index_last = -1
    for index, char in enumerate(chars):
        x, y = VOWEL_INDEX_MAP.get(char, (-1, -1))
        if x != -1:
            if vowel_index_last == -1:
                vowel_index_last = index
            else:
                if index - vowel_index_last != 1:
                    return False
                vowel_index_last = index
    return True
    
def are_vowels_adjacent(word):
    last_vowel_index = -1

    for index, char in enumerate(word):
        if char in VOWEL_INDEX_MAP:
            if last_vowel_index != -1 and index - last_vowel_index != 1:
                return False

            last_vowel_index = index

    return True

def normalize_tone_mark(sentence):
    """Normalize tone mark positions for all words in a Vietnamese sentence."""
    """
        Chuyển câu tiếng việt về chuẩn gõ dấu kiểu cũ.
        :param sentence:
        :return:
        """
    # sentence = sentence.lower()
    words = sentence.split()
    for index, word in enumerate(words):
        words[index] = normalize_word_tone_mark(word)
    return ' '.join(words)


"""
    End section: Chuyển câu văn về cách gõ dấu kiểu cũ: dùng òa úy thay oà uý
    Xem tại đây: https://vi.wikipedia.org/wiki/Quy_t%E1%BA%AFc_%C4%91%E1%BA%B7t_d%E1%BA%A5u_thanh_trong_ch%E1%BB%AF_qu%E1%BB%91c_ng%E1%BB%AF
"""


if __name__ == "__main__":
    print(normalize_tone_mark("hoà khoá úy uý"))
