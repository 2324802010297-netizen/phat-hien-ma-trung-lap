from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch

ANH = Path(__file__).resolve().parent.parent / "docs" / "hinh_anh"
plt.rcParams["font.family"] = "Arial"

XANH = "#0f766e"
NHAT = "#e6f4f1"
XAM = "#f1f5f9"
CHU = "#1e293b"


def hop(ax, x, y, w, h, tieu_de, dong=(), nen=NHAT, vien=XANH):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.12",
                                facecolor=nen, edgecolor=vien, linewidth=1.6))
    ax.text(x + w / 2, y + h - 0.32, tieu_de, ha="center", va="top", fontsize=12.5,
            fontweight="bold", color=CHU)
    for i, d in enumerate(dong):
        ax.text(x + w / 2, y + h - 0.85 - i * 0.42, d, ha="center", va="top", fontsize=10.5, color=CHU)


def mui_ten(ax, a, b, nhan="", lech=(0, 0), kieu="-|>", net="-"):
    ax.add_patch(FancyArrowPatch(a, b, arrowstyle=kieu, mutation_scale=16, linewidth=1.5,
                                 color="#334155", linestyle=net))
    if nhan:
        ax.text((a[0] + b[0]) / 2 + lech[0], (a[1] + b[1]) / 2 + lech[1], nhan, ha="center",
                va="center", fontsize=10, color="#334155",
                bbox=dict(facecolor="white", edgecolor="none", pad=1.5))


def ve_kien_truc():
    fig, ax = plt.subplots(figsize=(12, 6.9))
    ax.set_xlim(0, 16)
    ax.set_ylim(0.3, 9.0)
    ax.axis("off")

    hop(ax, 0.3, 6.6, 3.6, 2.0, "Người dùng", ["Trình duyệt web", "(sinh viên, giảng viên)"], nen=XAM, vien="#64748b")
    hop(ax, 0.3, 3.9, 3.6, 2.0, "Công cụ gọi API", ["curl, script", "header X-API-Key"], nen=XAM, vien="#64748b")
    hop(ax, 0.3, 0.6, 3.6, 2.0, "UptimeRobot", ["Ping /health 5 phút/lần", "Gửi email khi lỗi"], nen=XAM, vien="#64748b")

    hop(ax, 5.4, 3.4, 5.4, 5.2, "Render Web Service (PaaS)",
        ["Gói Free, region Singapore", "Flask + gunicorn",
         "/  /so-sanh  /bao-cao (giao diện)", "/api/submit  /api/compare",
         "/api/ma-khung  /api/report/<mã>", "/health (kiểm tra database)",
         "Log JSON một dòng ra stdout", "Bí mật trong biến môi trường",
         "(API_KEY, MONGODB_URI)"])
    hop(ax, 5.4, 0.6, 5.4, 2.0, "Render Logs và Events", ["Xem log, lịch sử deploy", "Health check của Render"],
        nen=XAM, vien="#64748b")

    hop(ax, 12.4, 3.4, 3.4, 5.2, "MongoDB Atlas",
        ["Cluster M0 (Free)", "AWS Singapore", "Replica Set 3 node", "Database clonedb",
         "- submissions", "- skeletons", "Chỉ lưu dấu vân,", "không lưu mã nguồn"])
    hop(ax, 12.4, 0.6, 3.4, 2.0, "GitHub", ["Mã nguồn, render.yaml", "Tự deploy khi commit"], nen=XAM, vien="#64748b")

    mui_ten(ax, (3.9, 7.6), (5.4, 7.6), "HTTPS", lech=(0, 0.3))
    mui_ten(ax, (3.9, 4.9), (5.4, 4.9), "HTTPS + API key", lech=(0, 0.3))
    mui_ten(ax, (3.9, 1.6), (5.4, 3.7), "GET /health", lech=(-0.55, 0.1))
    mui_ten(ax, (10.8, 6.0), (12.4, 6.0), "TLS", lech=(0, 0.3))
    mui_ten(ax, (8.1, 3.4), (8.1, 2.6), "stdout", lech=(0.6, 0))
    mui_ten(ax, (12.4, 2.4), (10.8, 3.6), "build, deploy", lech=(0.9, 0.05))

    fig.savefig(ANH / "ch2_kien_truc.png", dpi=200, bbox_inches="tight")
    plt.close(fig)


def ve_luong():
    fig, ax = plt.subplots(figsize=(12, 2.9))
    ax.set_xlim(0, 16)
    ax.set_ylim(1.5, 4.8)
    ax.axis("off")
    buoc = [
        ("1. Tách token", ["tree-sitter", "Python"]),
        ("2. Chuẩn hóa", ["tên → V, hằng → C", "bỏ chú thích"]),
        ("3. k-gram", ["k token liên tiếp", "băm MD5, 64 bit"]),
        ("4. Winnowing", ["cửa sổ w giá trị băm", "giữ giá trị nhỏ nhất"]),
        ("5. So khớp", ["bỏ dấu vân mã khung", "containment, ngưỡng"]),
    ]
    rong = 2.75
    for i, (ten, dong) in enumerate(buoc):
        x = 0.2 + i * 3.18
        hop(ax, x, 2.6, rong, 2.0, ten, dong)
        if i < len(buoc) - 1:
            mui_ten(ax, (x + rong, 3.6), (x + 3.18, 3.6))
    ax.text(0.2 + rong / 2, 2.1, "File .py", ha="center", fontsize=10.5, color="#475569")
    ax.text(0.2 + 1 * 3.18 + rong / 2, 2.1, "def tong(a, b): → def V ( V , V ) :", ha="center",
            fontsize=9.5, color="#475569")
    ax.text(0.2 + 3 * 3.18 + rong / 2, 2.1, "Lưu vào MongoDB Atlas", ha="center", fontsize=10.5, color="#475569")
    ax.text(0.2 + 4 * 3.18 + rong / 2, 2.1, "Độ tương đồng, dòng trùng", ha="center", fontsize=10.5,
            color="#475569")
    fig.savefig(ANH / "ch2_luong_xu_ly.png", dpi=200, bbox_inches="tight")
    plt.close(fig)


if __name__ == "__main__":
    ANH.mkdir(parents=True, exist_ok=True)
    ve_kien_truc()
    ve_luong()
    print("Da ve ch2_kien_truc.png, ch2_luong_xu_ly.png")
