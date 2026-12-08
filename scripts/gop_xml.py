"""Gộp nhiều file CVAT for images 1.1 (mỗi bạn một phần ảnh) thành một file nộp.

Ví dụ:
  python scripts/gop_xml.py oms  exports/before/oms.xml  parts/before/oms_*.xml
  python scripts/gop_xml.py pose exports/before/pose.xml parts/before/pose_*.xml

- oms : giữ đủ 20 ảnh bài làm (split=work) theo work/images.jsonl.
- pose: giữ đúng 8 ảnh pose_required=true.
Ảnh chưa ai gán vẫn có thẻ <image> rỗng. Bỏ khối <meta> (tên tài khoản CVAT).
Báo lỗi nếu cùng một ảnh có nhãn ở hai file, hoặc kích thước lệch manifest.
"""
import argparse
import json
import sys
import xml.etree.ElementTree as ET
from pathlib import Path


def load_rows(manifest: Path, split: str) -> list[dict]:
    rows = []
    for line in manifest.read_text(encoding="utf-8-sig").splitlines():
        if line.strip():
            row = json.loads(line)
            if row.get("split") == split:
                rows.append(row)
    return sorted(rows, key=lambda r: r["file_name"])


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("kind", choices=["oms", "pose"])
    ap.add_argument("out")
    ap.add_argument("inputs", nargs="+")
    ap.add_argument("--manifest", default="work/images.jsonl")
    ap.add_argument("--split", default="work")
    args = ap.parse_args()

    rows = load_rows(Path(args.manifest), args.split)
    if args.kind == "pose":
        rows = [r for r in rows if r.get("pose_required") is True]
    if not rows:
        print("Không thấy ảnh nào trong manifest. Đã chạy install-pack chưa?", file=sys.stderr)
        return 2
    wanted = {r["file_name"]: r for r in rows}

    found: dict[str, tuple[str, ET.Element]] = {}
    problems = []
    for path in args.inputs:
        root = ET.parse(path).getroot()
        for image in root.findall("image"):
            name = image.get("name", "")
            if name not in wanted:
                print(f"  bỏ qua {name} trong {path} (không thuộc bộ {args.kind})")
                continue
            row = wanted[name]
            size = (int(image.get("width", 0)), int(image.get("height", 0)))
            if size != (row["width"], row["height"]):
                problems.append(f"{name}: kích thước {size} lệch manifest ({row['width']}, {row['height']}) trong {path}")
            has_labels = len(list(image)) > 0
            if name in found:
                prev_path, prev = found[name]
                if has_labels and len(list(prev)) > 0:
                    problems.append(f"{name}: có nhãn ở cả {prev_path} và {path}. Chỉ giữ một bản.")
                    continue
                if not has_labels:
                    continue
            found[name] = (path, image)

    if problems:
        print("Chưa gộp được:", *problems, sep="\n  ", file=sys.stderr)
        return 1

    out = ET.Element("annotations")
    ET.SubElement(out, "version").text = "1.1"
    empty = []
    for idx, row in enumerate(rows):
        name = row["file_name"]
        node = ET.SubElement(out, "image", {
            "id": str(idx), "name": name,
            "width": str(row["width"]), "height": str(row["height"]),
        })
        if name in found:
            for child in found[name][1]:
                node.append(child)
        if len(list(node)) == 0:
            empty.append(name)

    ET.indent(out, space="  ")
    Path(args.out).parent.mkdir(parents=True, exist_ok=True)
    ET.ElementTree(out).write(args.out, encoding="utf-8", xml_declaration=True)
    print(f"Đã ghi {args.out}: {len(rows)} ảnh, {len(rows) - len(empty)} ảnh có nhãn.")
    if empty:
        print("Ảnh chưa có nhãn (kiểm lại bằng mắt, ghế trống vẫn cần child_seat):", ", ".join(empty))
    return 0


if __name__ == "__main__":
    sys.exit(main())
