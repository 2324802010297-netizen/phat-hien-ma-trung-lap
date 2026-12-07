import copy
import re
import subprocess
import sys
from pathlib import Path

from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.style import WD_STYLE_TYPE
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

sys.path.insert(0, str(Path(__file__).resolve().parent))
import noi_dung_bao_cao as nd  # noqa: E402

GOC = Path(__file__).resolve().parent.parent
MAU = GOC / "docs" / "mau_bao_cao.docx"
ANH = GOC / "docs" / "hinh_anh"
KET_QUA = GOC / "docs" / "Nhom23_PhatHienMaTrungLap_BaoCao.docx"
FONT = "Times New Roman"


def dat_font(rpr_cha, ten=FONT):
    rpr = rpr_cha.get_or_add_rPr() if hasattr(rpr_cha, "get_or_add_rPr") else rpr_cha
    fonts = rpr.find(qn("w:rFonts"))
    if fonts is None:
        fonts = OxmlElement("w:rFonts")
        rpr.insert(0, fonts)
    for thuoc_tinh in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"):
        fonts.set(qn(thuoc_tinh), ten)


def tao_style(doc, ten, co=13, dam=False, nghieng=False, can=WD_ALIGN_PARAGRAPH.JUSTIFY, thut=1.0,
              truoc=0, sau=6, gian=1.3, cap=None, sang_trang=False, giu_sau=False, font=FONT):
    try:
        st = doc.styles[ten]
    except KeyError:
        st = doc.styles.add_style(ten, WD_STYLE_TYPE.PARAGRAPH)
    st.base_style = None
    st.font.size = Pt(co)
    st.font.bold = dam
    st.font.italic = nghieng
    st.font.color.rgb = RGBColor(0, 0, 0)
    st.font.name = font
    dat_font(st.element, font)
    pf = st.paragraph_format
    pf.alignment = can
    pf.first_line_indent = Cm(thut) if thut else Cm(0)
    pf.left_indent = Cm(0)
    pf.space_before = Pt(truoc)
    pf.space_after = Pt(sau)
    pf.line_spacing = gian
    pf.page_break_before = sang_trang
    pf.keep_with_next = giu_sau
    pf.widow_control = True
    ppr = st.element.get_or_add_pPr()
    for cu in ppr.findall(qn("w:outlineLvl")):
        ppr.remove(cu)
    if cap is not None:
        lvl = OxmlElement("w:outlineLvl")
        lvl.set(qn("w:val"), str(cap))
        ppr.append(lvl)
    return st


def tao_cac_style(doc):
    normal = doc.styles["Normal"]
    normal.font.name = FONT
    dat_font(normal.element)
    tao_style(doc, "Noi dung")
    tao_style(doc, "Heading 1", co=16, dam=True, can=WD_ALIGN_PARAGRAPH.CENTER, thut=0, sau=18,
              cap=0, sang_trang=True, giu_sau=True, gian=1.15)
    tao_style(doc, "Heading 2", co=14, dam=True, can=WD_ALIGN_PARAGRAPH.LEFT, thut=0, truoc=12,
              sau=6, cap=1, giu_sau=True, gian=1.15)
    tao_style(doc, "Heading 3", co=14, dam=True, nghieng=True, can=WD_ALIGN_PARAGRAPH.LEFT, thut=0,
              truoc=8, sau=6, cap=2, giu_sau=True, gian=1.15)
    tao_style(doc, "Tieu de phu", co=16, dam=True, can=WD_ALIGN_PARAGRAPH.CENTER, thut=0, sau=18,
              sang_trang=True, giu_sau=True, gian=1.15)
    tao_style(doc, "Ten bang", co=13, can=WD_ALIGN_PARAGRAPH.CENTER, thut=0, truoc=6, sau=6,
              giu_sau=True, gian=1.15)
    tao_style(doc, "Ten hinh", co=13, can=WD_ALIGN_PARAGRAPH.CENTER, thut=0, truoc=4, sau=10, gian=1.15)
    tao_style(doc, "Hinh", can=WD_ALIGN_PARAGRAPH.CENTER, thut=0, truoc=6, sau=0, giu_sau=True, gian=1.0)
    tao_style(doc, "Bang", co=12, can=WD_ALIGN_PARAGRAPH.LEFT, thut=0, sau=0, gian=1.1)
    tao_style(doc, "Cong thuc", can=WD_ALIGN_PARAGRAPH.CENTER, thut=0, truoc=3, sau=9)
    tao_style(doc, "Gach dau dong", thut=0, sau=3)
    tao_style(doc, "Ma nguon", co=10.5, can=WD_ALIGN_PARAGRAPH.LEFT, thut=0, sau=0, gian=1.0,
              font="Consolas")
    tao_style(doc, "Tai lieu", thut=0, sau=6, gian=1.2)
    for i in (1, 2, 3):
        st = tao_style(doc, f"TOC {i}", co=13, can=WD_ALIGN_PARAGRAPH.LEFT, thut=0, sau=3, gian=1.2)
        st.paragraph_format.left_indent = Cm(0.6 * (i - 1))
        tab = OxmlElement("w:tabs")
        t = OxmlElement("w:tab")
        t.set(qn("w:val"), "right")
        t.set(qn("w:leader"), "dot")
        t.set(qn("w:pos"), str(int(16 / 2.54 * 1440)))
        tab.append(t)
        st.element.get_or_add_pPr().append(tab)
    gdd = doc.styles["Gach dau dong"].paragraph_format
    gdd.left_indent = Cm(1.6)
    gdd.first_line_indent = Cm(-0.6)


def them_danh_so_gach(doc):
    numbering = doc.part.numbering_part.element
    ids = [int(a.get(qn("w:abstractNumId"))) for a in numbering.findall(qn("w:abstractNum"))]
    abs_id = max(ids + [0]) + 1
    a = OxmlElement("w:abstractNum")
    a.set(qn("w:abstractNumId"), str(abs_id))
    lvl = OxmlElement("w:lvl")
    lvl.set(qn("w:ilvl"), "0")
    for ten, gia_tri in (("w:start", "1"), ("w:numFmt", "bullet"), ("w:lvlText", "-"), ("w:lvlJc", "left")):
        e = OxmlElement(ten)
        e.set(qn("w:val"), gia_tri)
        lvl.append(e)
    ppr = OxmlElement("w:pPr")
    ind = OxmlElement("w:ind")
    ind.set(qn("w:left"), str(int(1.6 / 2.54 * 1440)))
    ind.set(qn("w:hanging"), str(int(0.6 / 2.54 * 1440)))
    ppr.append(ind)
    lvl.append(ppr)
    a.append(lvl)
    nums = numbering.findall(qn("w:num"))
    if nums:
        nums[0].addprevious(a)
    else:
        numbering.append(a)
    num_ids = [int(n.get(qn("w:numId"))) for n in nums]
    num_id = max(num_ids + [0]) + 1
    n = OxmlElement("w:num")
    n.set(qn("w:numId"), str(num_id))
    ref = OxmlElement("w:abstractNumId")
    ref.set(qn("w:val"), str(abs_id))
    n.append(ref)
    numbering.append(n)
    return num_id


def dat_chu(p, text):
    runs = p.runs
    runs[0].text = text
    for r in runs[1:]:
        r._element.getparent().remove(r._element)


def sua_bia(doc):
    for p in doc.paragraphs:
        t = p.text.strip()
        if t.startswith("BÁO CÁO [TIỂU LUẬN"):
            dat_chu(p, "BÁO CÁO ĐỒ ÁN")
        elif t.startswith("HỌC PHẦN: [TÊN HỌC PHẦN]"):
            dat_chu(p, "HỌC PHẦN: ĐIỆN TOÁN ĐÁM MÂY (LING042)")
        elif t == "[TÊN ĐỀ TÀI]":
            dat_chu(p, nd.TEN_DE_TAI.upper())
        elif t.startswith("(Thay thế và xóa toàn bộ"):
            p._element.getparent().remove(p._element)
        elif t.startswith("TP. HỒ CHÍ MINH, NĂM"):
            dat_chu(p, "TP. HỒ CHÍ MINH, NĂM 2026")
    trong = []
    for p in doc.paragraphs:
        if p.text.startswith("HỌC PHẦN:"):
            nxt = p._p.getnext()
            if nxt is not None and nxt.tag == qn("w:p") and not "".join(nxt.itertext()).strip():
                trong.append(nxt)
    for el in trong:
        el.getparent().remove(el)
    tv = doc.tables[0]
    for j, w in enumerate([1.3, 6.4, 3.9, 3.4]):
        tv.columns[j].width = Cm(w)
        for o in tv.columns[j].cells:
            o.width = Cm(w)
    for i, (ten, mssv, lop) in enumerate(nd.THANH_VIEN, start=1):
        o = tv.rows[i].cells
        dat_chu(o[1].paragraphs[0], ten)
        dat_chu(o[2].paragraphs[0], mssv)
        dat_chu(o[3].paragraphs[0], lop)
    lop = doc.tables[1]
    for i, gia_tri in enumerate(["VCNS.CQ.T101", "23", "ThS. Nguyễn Đình Thọ"]):
        dat_chu(lop.rows[i].cells[1].paragraphs[0], gia_tri)


def xoa_huong_dan(doc):
    body = doc.element.body
    con = list(body.iterchildren())
    vi_tri = next(i for i, el in enumerate(con) if el.tag == qn("w:p") and el.xpath("./w:pPr/w:sectPr"))
    for el in con[vi_tri + 1:]:
        if el.tag != qn("w:sectPr"):
            body.remove(el)


def them_truong(p, lenh, chu_tam="Nhấn chuột phải, chọn Update Field để cập nhật."):
    def fld(kieu):
        r = OxmlElement("w:r")
        c = OxmlElement("w:fldChar")
        c.set(qn("w:fldCharType"), kieu)
        r.append(c)
        return r

    p._p.append(fld("begin"))
    r = OxmlElement("w:r")
    it = OxmlElement("w:instrText")
    it.set(qn("xml:space"), "preserve")
    it.text = f" {lenh} "
    r.append(it)
    p._p.append(r)
    p._p.append(fld("separate"))
    if chu_tam:
        p.add_run(chu_tam)
    p._p.append(fld("end"))


class BoDem:
    def __init__(self, noi_dung):
        self.so = {}
        self.cite = {}
        chuong = ""
        dem = {"H": 0, "B": 0}
        for muc in noi_dung:
            if muc[0] == "chuong":
                chuong = muc[1]
                dem = {"H": 0, "B": 0}
            elif muc[0] in ("hinh", "bang"):
                loai = "H" if muc[0] == "hinh" else "B"
                dem[loai] += 1
                self.so[(loai, muc[1])] = f"{chuong}.{dem[loai]}"

    def thay(self, text):
        def tham_chieu(m):
            loai, khoa = m.group(1), m.group(2)
            if (loai, khoa) not in self.so:
                raise KeyError(f"Thieu {loai}:{khoa}")
            return ("Hình " if loai == "H" else "Bảng ") + self.so[(loai, khoa)]

        def trich_dan(m):
            ket_qua = []
            for khoa in [k.strip().lstrip("@") for k in m.group(1).split(";")]:
                if khoa not in nd.TAI_LIEU:
                    raise KeyError(f"Thieu tai lieu {khoa}")
                if khoa not in self.cite:
                    self.cite[khoa] = len(self.cite) + 1
                ket_qua.append(f"[{self.cite[khoa]}]")
            return ", ".join(ket_qua)

        text = re.sub(r"\{([HB]):([a-z0-9_]+)\}", tham_chieu, text)
        return re.sub(r"\[(@[^\]]+)\]", trich_dan, text)


def tieu_de_bang_hinh(doc, style, nhan, ten, bo_dem):
    p = doc.add_paragraph(style=style)
    r = p.add_run(nhan + ". ")
    r.bold = True
    p.add_run(bo_dem.thay(ten))
    muc = (nhan + ". " + bo_dem.thay(ten)).replace('"', "'")
    loai = "B" if style == "Ten bang" else "H"
    them_truong(p, f'TC "{muc}" \\f {loai} \\l 1', "")
    return p


def o_bang(cell, text, dam=False, can=WD_ALIGN_PARAGRAPH.LEFT, nen=None, co=None):
    p = cell.paragraphs[0]
    p.style = "Bang"
    p.alignment = can
    dong = str(text).split("\n")
    for i, d in enumerate(dong):
        if i:
            p = cell.add_paragraph(style="Bang")
            p.alignment = can
        r = p.add_run(d)
        r.bold = dam
        if co:
            r.font.size = Pt(co)
    if nen:
        tcpr = cell._tc.get_or_add_tcPr()
        shd = OxmlElement("w:shd")
        shd.set(qn("w:val"), "clear")
        shd.set(qn("w:color"), "auto")
        shd.set(qn("w:fill"), nen)
        tcpr.append(shd)


def ve_bang(doc, cot, hang, rong, can_cot=None, bo_dem=None, co=None):
    bang = doc.add_table(rows=1 + len(hang), cols=len(cot))
    bang.style = doc.styles["Table Grid"]
    bang.alignment = WD_TABLE_ALIGNMENT.CENTER
    bang.autofit = False
    can_cot = can_cot or ["l"] * len(cot)
    ma_can = {"l": WD_ALIGN_PARAGRAPH.LEFT, "c": WD_ALIGN_PARAGRAPH.CENTER, "r": WD_ALIGN_PARAGRAPH.RIGHT}
    for j, ten in enumerate(cot):
        o_bang(bang.rows[0].cells[j], ten, dam=True, can=WD_ALIGN_PARAGRAPH.CENTER, nen="E7EEF3", co=co)
    for i, dong in enumerate(hang, start=1):
        for j, gia_tri in enumerate(dong):
            text = bo_dem.thay(str(gia_tri)) if bo_dem else str(gia_tri)
            o_bang(bang.rows[i].cells[j], text, can=ma_can[can_cot[j]], co=co)
    for j, w in enumerate(rong):
        bang.columns[j].width = Cm(w)
    for dong in bang.rows:
        for j, o in enumerate(dong.cells):
            o.width = Cm(rong[j])
    for dong in bang.rows[:-1]:
        for o in dong.cells:
            for para in o.paragraphs:
                para.paragraph_format.keep_with_next = True
    trpr = bang.rows[0]._tr.get_or_add_trPr()
    th = OxmlElement("w:tblHeader")
    th.set(qn("w:val"), "true")
    trpr.append(th)
    for dong in bang.rows:
        cs = OxmlElement("w:cantSplit")
        cs.set(qn("w:val"), "true")
        dong._tr.get_or_add_trPr().append(cs)
    return bang


def doan_trong(doc):
    p = doc.add_paragraph(style="Noi dung")
    p.paragraph_format.space_after = Pt(0)
    p.paragraph_format.line_spacing = 1.0
    r = p.add_run()
    r.font.size = Pt(6)
    return p


def dung_noi_dung(doc, noi_dung, bo_dem, num_gach):
    for muc in noi_dung:
        loai = muc[0]
        if loai == "chuong":
            continue
        if loai in ("h1", "h2", "h3"):
            doc.add_paragraph(bo_dem.thay(muc[1]), style={"h1": "Heading 1", "h2": "Heading 2", "h3": "Heading 3"}[loai])
        elif loai == "tieu_de_phu":
            doc.add_paragraph(muc[1], style="Tieu de phu")
        elif loai == "p":
            doc.add_paragraph(bo_dem.thay(muc[1]), style="Noi dung")
        elif loai == "ct":
            doc.add_paragraph(bo_dem.thay(muc[1]), style="Cong thuc")
        elif loai == "ds":
            for y in muc[1]:
                p = doc.add_paragraph(bo_dem.thay(y), style="Gach dau dong")
                numpr = p._p.get_or_add_pPr().get_or_add_numPr()
                numpr.get_or_add_ilvl().val = 0
                numpr.get_or_add_numId().val = num_gach
        elif loai == "ma":
            for dong in muc[1]:
                p = doc.add_paragraph(dong if dong else " ", style="Ma nguon")
                ppr = p._p.get_or_add_pPr()
                shd = OxmlElement("w:shd")
                shd.set(qn("w:val"), "clear")
                shd.set(qn("w:color"), "auto")
                shd.set(qn("w:fill"), "F2F2F2")
                ppr.append(shd)
                p.paragraph_format.left_indent = Cm(0.5)
            doan_trong(doc)
        elif loai == "bang":
            _, khoa, ten, cot, hang, rong = muc[:6]
            tuy_chon = muc[6] if len(muc) > 6 else {}
            tieu_de_bang_hinh(doc, "Ten bang", "Bảng " + bo_dem.so[("B", khoa)], ten, bo_dem)
            ve_bang(doc, cot, hang, rong, tuy_chon.get("can"), bo_dem, tuy_chon.get("co"))
            if tuy_chon.get("nguon"):
                p = doc.add_paragraph(bo_dem.thay(tuy_chon["nguon"]), style="Bang")
                p.alignment = WD_ALIGN_PARAGRAPH.LEFT
                p.paragraph_format.space_before = Pt(3)
                p.runs[0].italic = True
            doan_trong(doc)
        elif loai == "hinh":
            _, khoa, file, ten, rong = muc[:5]
            p = doc.add_paragraph(style="Hinh")
            p.add_run().add_picture(str(ANH / file), width=Cm(rong))
            tieu_de_bang_hinh(doc, "Ten hinh", "Hình " + bo_dem.so[("H", khoa)], ten, bo_dem)
        elif loai == "trang_moi":
            p = doc.add_paragraph(style="Noi dung")
            p.paragraph_format.page_break_before = True
        elif loai == "toc":
            p = doc.add_paragraph(style="Noi dung")
            p.paragraph_format.first_line_indent = Cm(0)
            them_truong(p, muc[1])
        elif loai == "ngat_phan":
            them_ngat_phan(doc)
        elif loai == "bang_pc":
            hang = [[str(i), ten, mssv, "Nhóm trưởng" if i == 1 else "Thành viên", "[điền]", "[điền]"]
                    for i, (ten, mssv, _) in enumerate(nd.THANH_VIEN, start=1)]
            hang.append(["", "Tổng", "", "", "", "100"])
            ve_bang(doc, ["STT", "Họ và tên", "MSSV", "Vai trò", "Nhiệm vụ", "Đóng góp (%)"], hang,
                    [1.1, 4.4, 3.2, 2.6, 3.0, 1.7], ["c", "l", "c", "c", "l", "c"])
            doan_trong(doc)
        elif loai == "bang_vt":
            ve_bang(doc, ["Từ viết tắt", "Tiếng Anh", "Nghĩa tiếng Việt"], [list(x) for x in nd.TU_VIET_TAT],
                    [2.6, 6.6, 6.8], ["l", "l", "l"])
        elif loai == "ma_render":
            dung_noi_dung(doc, [("ma", (GOC / "render.yaml").read_text(encoding="utf-8").splitlines())],
                          bo_dem, num_gach)
        elif loai == "tai_lieu":
            for khoa, so in sorted(bo_dem.cite.items(), key=lambda x: x[1]):
                p = doc.add_paragraph(style="Tai lieu")
                p.paragraph_format.left_indent = Cm(1.0)
                p.paragraph_format.first_line_indent = Cm(-1.0)
                p.add_run(f"[{so}]\t{nd.TAI_LIEU[khoa]}")
            chua_dung = [k for k in nd.TAI_LIEU if k not in bo_dem.cite]
            if chua_dung:
                raise ValueError(f"Tai lieu chua duoc trich dan: {chua_dung}")
        else:
            raise ValueError(loai)


def them_ngat_phan(doc):
    p = doc.add_paragraph(style="Noi dung")
    sect_cuoi = doc.element.body.find(qn("w:sectPr"))
    moi = copy.deepcopy(sect_cuoi)
    p._p.get_or_add_pPr().append(moi)


def dat_so_trang(section, kieu):
    sp = section._sectPr
    for cu in sp.findall(qn("w:pgNumType")):
        sp.remove(cu)
    pg = OxmlElement("w:pgNumType")
    pg.set(qn("w:fmt"), kieu)
    pg.set(qn("w:start"), "1")
    cols = sp.find(qn("w:cols"))
    if cols is not None:
        cols.addprevious(pg)
    else:
        sp.append(pg)


def cau_hinh_trang(doc):
    phan = doc.sections
    for i, s in enumerate(phan[1:], start=1):
        s.start_type = WD_SECTION.NEW_PAGE
        s.page_width = Cm(21.0)
        s.page_height = Cm(29.7)
        s.top_margin = Cm(2)
        s.bottom_margin = Cm(2)
        s.left_margin = Cm(3)
        s.right_margin = Cm(2)
        s.header_distance = Cm(1.0)
        s.footer_distance = Cm(1.0)
        s.footer.is_linked_to_previous = False
        chan = s.footer.paragraphs[0]
        chan.style = "Noi dung"
        chan.alignment = WD_ALIGN_PARAGRAPH.CENTER
        chan.paragraph_format.first_line_indent = Cm(0)
        them_truong(chan, "PAGE", "1")
        dat_so_trang(s, "lowerRoman" if i == 1 else "decimal")


def cap_nhat_bang_word(duong_dan, pdf=None):
    xuat = f'$d.ExportAsFixedFormat("{pdf}", 17)' if pdf else ""
    lenh = f"""
$ErrorActionPreference = "Stop"
$w = New-Object -ComObject Word.Application
$w.Visible = $false
$w.DisplayAlerts = 0
try {{
  $d = $w.Documents.Open("{duong_dan}", $false, $false, $false)
  $d.Fields.Update() | Out-Null
  foreach ($t in $d.TablesOfFigures) {{ $t.Update() | Out-Null }}
  foreach ($t in $d.TablesOfContents) {{ $t.Update() | Out-Null }}
  $d.Repaginate()
  foreach ($t in $d.TablesOfFigures) {{ $t.Update() | Out-Null }}
  foreach ($t in $d.TablesOfContents) {{ $t.Update() | Out-Null }}
  Write-Output ("SO_BANG_HINH=" + $d.TablesOfFigures.Count)
  $d.Save()
  Write-Output ("SO_TRANG=" + $d.ComputeStatistics(2))
  {xuat}
  $d.Close()
}} finally {{ $w.Quit() }}
"""
    kq = subprocess.run(["powershell", "-NoProfile", "-NonInteractive", "-Command", lenh],
                        capture_output=True, text=True, timeout=300)
    return kq.returncode == 0, (kq.stdout + kq.stderr).strip()


def main():
    doc = Document(str(MAU))
    tao_cac_style(doc)
    num_gach = them_danh_so_gach(doc)
    sua_bia(doc)
    xoa_huong_dan(doc)
    bo_dem = BoDem(nd.NOI_DUNG)
    dung_noi_dung(doc, nd.PHAN_DAU + nd.NOI_DUNG, bo_dem, num_gach)
    cau_hinh_trang(doc)
    doc.core_properties.title = nd.TEN_DE_TAI
    doc.core_properties.author = "Nhóm 23"
    doc.save(str(KET_QUA))
    print("Da luu", KET_QUA.relative_to(GOC))
    if "--khong-cap-nhat" not in sys.argv:
        pdf = None
        if "--pdf" in sys.argv:
            pdf = sys.argv[sys.argv.index("--pdf") + 1]
        ok, thong_bao = cap_nhat_bang_word(str(KET_QUA), pdf)
        print("Cap nhat muc luc bang Word:", "xong" if ok else "khong duoc (mo file trong Word, nhan F9)")
        print(thong_bao)


if __name__ == "__main__":
    main()
