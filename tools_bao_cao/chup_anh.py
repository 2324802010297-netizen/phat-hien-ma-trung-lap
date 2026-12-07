import html
import json
import os
import subprocess
import sys
import tempfile
import urllib.request
from pathlib import Path

from dotenv import load_dotenv
from playwright.sync_api import sync_playwright

GOC = Path(__file__).resolve().parent.parent
ANH = GOC / "docs" / "hinh_anh"
BASE = os.environ.get("BASE_URL", "https://phat-hien-ma-trung-lap.onrender.com")
MA_BAI_TAP = "demo_bao_cao"
MA_TRONG = "chua_co_bai_nao"
KICH_THUOC = {"width": 1440, "height": 900}


def so_bai_da_nop(key):
    req = urllib.request.Request(f"{BASE}/api/report/{MA_BAI_TAP}", headers={"X-API-Key": key})
    with urllib.request.urlopen(req, timeout=120) as res:
        return json.loads(res.read())["so_bai"]


def dat_key(page, key):
    page.fill("#api-key", key)
    page.dispatch_event("#api-key", "change")
    page.evaluate("document.activeElement.blur()")


def cho_trang_thai(page):
    page.wait_for_function(
        "document.querySelector('#trang-thai span').textContent !== 'Đang kiểm tra...'", timeout=120000)


def mo_trang(page, duong_dan, key):
    page.goto(BASE + duong_dan, wait_until="networkidle", timeout=120000)
    cho_trang_thai(page)
    dat_key(page, key)


def nop_bai(page, nhom, file):
    page.fill("#form-nop input[name=ma_bai_tap]", MA_BAI_TAP)
    page.fill("#form-nop input[name=nhom]", nhom)
    page.set_input_files("#form-nop input[type=file]", str(GOC / file))
    page.click("#form-nop button[type=submit]")
    page.wait_for_selector("#toast:not([hidden])", timeout=120000)


def chup(page, ten, **tuy_chon):
    page.screenshot(path=str(ANH / ten), **tuy_chon)
    print("Da chup", ten)


def chup_health(page):
    page.set_viewport_size({"width": 760, "height": 300})
    page.goto(BASE + "/health", wait_until="networkidle", timeout=120000)
    page.evaluate("""() => {
        const pre = document.querySelector("pre");
        const dep = JSON.stringify(JSON.parse(pre.textContent), null, 2);
        document.body.replaceChildren(pre);
        pre.textContent = dep;
    }""")
    page.add_style_tag(content="body { zoom: 1.6; } pre { display: inline-block; padding: 8px 24px; }")
    page.locator("pre").screenshot(path=str(ANH / "ch6_health.png"))
    print("Da chup ch6_health.png")


def chup_web(key):
    with sync_playwright() as p:
        trinh_duyet = p.chromium.launch()
        page = trinh_duyet.new_page(viewport=KICH_THUOC)

        mo_trang(page, "/", key)
        chup(page, "ch1_trang_chu.png")

        so_bai = so_bai_da_nop(key)
        if so_bai < 2 or not (ANH / "ch5_nop_bai.png").exists():
            if so_bai == 0:
                nop_bai(page, "nhom01", "samples/bai_goc.py")
            nop_bai(page, "nhom02", "samples/bai_doi_ten.py")
            page.wait_for_selector("#ds-trung .resultrow")
            chup(page, "ch5_nop_bai.png")

        mo_trang(page, "/", key)
        page.click("details.card summary")
        page.wait_for_selector("#form-khung", state="visible")
        chup(page, "ch5_ma_khung.png", full_page=True)

        mo_trang(page, "/so-sanh", key)
        page.set_input_files("input[name=file_a]", str(GOC / "samples/bai_goc.py"))
        page.set_input_files("input[name=file_b]", str(GOC / "samples/bai_doi_ten.py"))
        page.click("#form-so-sanh button[type=submit]")
        page.wait_for_selector("#ket-qua:not([hidden])", timeout=120000)
        page.evaluate("window.scrollTo(0, document.querySelector('#vong-diem').getBoundingClientRect().top + window.scrollY - 20)")
        chup(page, "ch5_so_sanh.png")
        page.evaluate("window.scrollTo(0, document.body.scrollHeight)")
        chup(page, "ch5_so_sanh_doan_trung.png")

        mo_trang(page, "/bao-cao", key)
        page.fill("#form-bao-cao input[name=ma_bai_tap]", MA_BAI_TAP)
        page.click("#form-bao-cao button[type=submit]")
        page.wait_for_selector("#ket-qua:not([hidden])", timeout=120000)
        chup(page, "ch5_bao_cao.png", full_page=True)

        page.fill("#form-bao-cao input[name=ma_bai_tap]", MA_TRONG)
        page.click("#form-bao-cao button[type=submit]")
        page.wait_for_selector("#trong:not([hidden])", timeout=120000)
        chup(page, "ch5_bao_cao_trong.png")

        mo_trang(page, "/", key)
        dat_key(page, "")
        page.fill("#form-nop input[name=ma_bai_tap]", MA_BAI_TAP)
        page.fill("#form-nop input[name=nhom]", "nhom03")
        page.set_input_files("#form-nop input[type=file]", str(GOC / "samples/bai_goc.py"))
        page.click("#form-nop button[type=submit]")
        page.wait_for_selector("#toast.loi:not([hidden])", timeout=120000)
        chup(page, "ch4_loi_401.png")

        mo_trang(page, "/", key)
        with tempfile.TemporaryDirectory() as tam:
            file_txt = Path(tam) / "bai_lam.txt"
            file_txt.write_text("print('xin chao')\n", encoding="utf-8")
            page.fill("#form-nop input[name=ma_bai_tap]", MA_BAI_TAP)
            page.fill("#form-nop input[name=nhom]", "nhom03")
            page.set_input_files("#form-nop input[type=file]", str(file_txt))
        page.evaluate("""() => {
            const fd = new FormData();
            fd.append("ma_bai_tap", "demo_bao_cao");
            fd.append("nhom", "nhom03");
            fd.append("file", new Blob(["print('xin chao')\\n"]), "bai_lam.txt");
            return goiApi("/api/submit", {method: "POST", body: fd});
        }""")
        page.wait_for_selector("#toast.loi:not([hidden])", timeout=120000)
        chup(page, "ch6_loi_file.png")

        chup_health(page)
        trinh_duyet.close()


def chay_lenh(lenh):
    kq = subprocess.run(lenh, cwd=GOC, capture_output=True, text=True, encoding="utf-8")
    return kq.stdout + kq.stderr


def anh_terminal(page, ten, khoi):
    noi_dung = ""
    for lenh, ket_qua in khoi:
        noi_dung += f'<span class="nhac">PS phat_hien_ma_trung_lap&gt;</span> {html.escape(lenh)}\n'
        noi_dung += html.escape(ket_qua.rstrip()) + "\n\n"
    trang = f"""<!doctype html><html><head><meta charset="utf-8"><style>
body {{ margin: 0; background: #1e1e1e; }}
.cua_so {{ width: 1100px; background: #0c0c0c; border: 1px solid #3c3c3c; }}
.thanh {{ background: #2d2d2d; color: #ccc; font: 13px Segoe UI, sans-serif; padding: 8px 12px; }}
pre {{ margin: 0; padding: 14px 16px; color: #e5e5e5; font: 14px/1.45 Consolas, monospace; white-space: pre-wrap; }}
.nhac {{ color: #6fc3df; }}
</style></head><body><div class="cua_so"><div class="thanh">Windows PowerShell</div><pre>{noi_dung.rstrip()}</pre></div></body></html>"""
    page.set_content(trang)
    page.locator(".cua_so").screenshot(path=str(ANH / ten))
    print("Da chup", ten)


def chup_terminal():
    py = sys.executable
    pytest_out = chay_lenh([py, "-m", "pytest", "-q", "-p", "no:cacheprovider"])
    cli_khoi = [
        ("python cli.py samples/bai_goc.py samples/bai_doi_ten.py",
         chay_lenh([py, "cli.py", "samples/bai_goc.py", "samples/bai_doi_ten.py"])),
        ("python cli.py samples/bai_goc.py samples/bai_khac.py",
         chay_lenh([py, "cli.py", "samples/bai_goc.py", "samples/bai_khac.py"])),
        ("python cli.py --dir samples", chay_lenh([py, "cli.py", "--dir", "samples"])),
    ]
    with sync_playwright() as p:
        trinh_duyet = p.chromium.launch()
        page = trinh_duyet.new_page(viewport={"width": 1100, "height": 600})
        anh_terminal(page, "ch3_pytest.png", [("pytest -q", pytest_out)])
        anh_terminal(page, "ch3_cli.png", cli_khoi)
        trinh_duyet.close()


def chep_bieu_do():
    for ten in ["heatmap_f1", "heatmap_khoang_cach", "do_ben_theo_cuong_do", "am_tinh",
                "so_sanh_jplag", "so_sanh_jplag_cuong_do"]:
        (ANH / f"ch3_{ten}.png").write_bytes((GOC / "experiments" / "results" / f"{ten}.png").read_bytes())
        print("Da chep", f"ch3_{ten}.png")


def main():
    load_dotenv(GOC / ".env")
    key = os.environ.get("API_KEY", "")
    if not key:
        sys.exit("Chua co bien moi truong API_KEY")
    ANH.mkdir(parents=True, exist_ok=True)
    phan = sys.argv[1] if len(sys.argv) > 1 else "tat_ca"
    if phan in ("web", "tat_ca"):
        chup_web(key)
    if phan in ("terminal", "tat_ca"):
        chup_terminal()
    if phan in ("bieu_do", "tat_ca"):
        chep_bieu_do()


if __name__ == "__main__":
    main()
