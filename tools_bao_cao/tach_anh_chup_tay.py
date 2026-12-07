import re
import sys
from pathlib import Path

import docx

GOC = Path(__file__).resolve().parent.parent
NGUON = GOC / "docs" / "anh_chup_tay.docx"
DICH = GOC / "docs" / "hinh_anh"
W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
A = "{http://schemas.openxmlformats.org/drawingml/2006/main}"
R = "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}"


def main():
    d = docx.Document(str(NGUON))
    DICH.mkdir(parents=True, exist_ok=True)
    van_ban = ""
    nhan_truoc = None
    so_anh = 0
    print(f"{'STT':<4}{'Anh trong docx':<26}{'Nhan dung truoc':<36}{'Kich thuoc'}")
    for el in d.element.body.iter():
        if el.tag == W + "t":
            van_ban += el.text or ""
            tim = re.findall(r"(ch\d_[a-z0-9_]+\.png)", van_ban)
            if tim:
                nhan_truoc = tim[-1]
        elif el.tag == A + "blip":
            so_anh += 1
            phan = d.part.related_parts[el.get(R + "embed")]
            if not nhan_truoc:
                sys.exit(f"Anh {so_anh} khong co nhan dung truoc")
            (DICH / nhan_truoc).write_bytes(phan.blob)
            print(f"{so_anh:<4}{phan.partname:<26}{nhan_truoc:<36}{len(phan.blob)} byte")
            nhan_truoc = None
            van_ban = ""
    print(f"Tong: {so_anh} anh")


if __name__ == "__main__":
    main()
