#!/usr/bin/env python3
"""
Da Nang Rentals -> Facebook Page autopost (official Graph API only).

Flow:
  1. Read listings from a JSON file exported from the site (Owner panel > Export listings).
  2. Skip listings already posted (kept in posted.json).
  3. Build a designed square image (photo collage + panel with price, specs, contact).
  4. Build a caption from the listing content.
  5. Post to your Facebook Page, ONLY when run with --post and the token is set.

Default is a dry run: it writes the image and caption to ./out and posts nothing.

Setup (once):
  pip install pillow requests
  export FB_PAGE_ID="your_page_id"
  export FB_PAGE_TOKEN="your_page_access_token"   # keep secret; never commit or share

Usage:
  python autopost.py listings.json                # dry run, makes ./out/<id>.png + .txt
  python autopost.py listings.json --post --limit 1   # really post 1 new listing
"""
import argparse
import io
import json
import os
import re
import sys
from pathlib import Path

import requests
from PIL import Image, ImageDraw, ImageFont, ImageOps

GRAPH_VERSION = "v21.0"  # check Meta's current version before going live
SIZE = 1080
PANEL_H = 380
VIEW_LABEL = {"none": "No view", "river": "River view", "sea": "Sea view", "garden": "Garden view", "other": "Other view"}
FONT_BOLD = ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
             "/System/Library/Fonts/Supplemental/Arial Bold.ttf",
             "C:\\Windows\\Fonts\\arialbd.ttf"]
FONT_REG = ["/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
            "/System/Library/Fonts/Supplemental/Arial.ttf",
            "C:\\Windows\\Fonts\\arial.ttf"]


def font(paths, size):
    for p in paths:
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


def fmt_usd(n):
    return "${:,.0f}".format(float(n))


def load_photo(src, base_dir):
    """Load a photo from a local path (relative to the JSON file) or an https URL."""
    try:
        if src.startswith("https://"):
            r = requests.get(src, timeout=20)
            r.raise_for_status()
            return Image.open(io.BytesIO(r.content)).convert("RGB")
        path = (base_dir / src).resolve()
        return Image.open(path).convert("RGB")
    except Exception as e:  # a bad photo should not stop the whole listing
        print(f"  ! photo skipped ({src}): {e}")
        return None


def cover(img, w, h):
    return ImageOps.fit(img, (w, h), Image.LANCZOS)


def wrap(draw, text, fnt, max_w, max_lines):
    words, lines, line = str(text).split(), [], ""
    for w in words:
        test = (line + " " + w).strip()
        if draw.textlength(test, font=fnt) <= max_w:
            line = test
        else:
            if line:
                lines.append(line)
            line = w
        if len(lines) == max_lines:
            break
    if line and len(lines) < max_lines:
        lines.append(line)
    return lines[:max_lines]


def build_image(listing, photos):
    canvas = Image.new("RGB", (SIZE, SIZE), (15, 118, 110))
    top = SIZE - PANEL_H
    if photos:
        if len(photos) == 1:
            canvas.paste(cover(photos[0], SIZE, top), (0, 0))
        elif len(photos) == 3:  # one large photo left, two stacked right
            half, rh = SIZE // 2, top // 2
            canvas.paste(cover(photos[0], half, top), (0, 0))
            canvas.paste(cover(photos[1], half, rh), (half, 0))
            canvas.paste(cover(photos[2], half, top - rh), (half, rh))
        else:
            rows = (len(photos) + 1) // 2
            cw, ch = SIZE // 2, top // rows
            for i, ph in enumerate(photos):
                canvas.paste(cover(ph, cw, ch), ((i % 2) * cw, (i // 2) * ch))
    draw = ImageDraw.Draw(canvas)
    draw.rectangle([0, top, SIZE, SIZE], fill=(17, 24, 39))
    # "For rent" badge
    draw.rounded_rectangle([40, 40, 340, 112], radius=14, fill=(15, 118, 110))
    draw.text((190, 76), "FOR RENT", font=font(FONT_BOLD, 40), fill="white", anchor="mm")
    # Title
    y = top + 26
    for line in wrap(draw, listing["title"], font(FONT_BOLD, 50), SIZE - 96, 2):
        draw.text((48, y), line, font=font(FONT_BOLD, 50), fill="white")
        y += 58
    # Price
    draw.text((48, top + 150), f"{fmt_usd(listing['price'])} / month", font=font(FONT_BOLD, 60), fill=(153, 246, 228))
    # Specs
    specs = [f"{listing.get('district', '')}, Da Nang",
             f"{listing.get('bedrooms', '-')} bd · {listing.get('bathrooms', '-')} ba"
             + (f" · {listing['area']} m²" if listing.get("area") else ""),
             VIEW_LABEL.get(listing.get("view", "none"), "")
             + (" · Furnished" if listing.get("furnished") else "")
             + (" · Pets OK" if listing.get("pets") else "")]
    for i, t in enumerate(specs):
        draw.text((48, top + 222 + i * 32), t, font=font(FONT_REG, 27), fill=(229, 231, 235))
    # Contact
    contact = listing.get("contact") or listing.get("site_contact") or "see our page"
    draw.text((48, top + 332), f"Contact: {contact}"[:70], font=font(FONT_BOLD, 27), fill=(153, 246, 228))
    return canvas


def build_caption(listing, site):
    tags = ["#DaNangRental", "#DaNangApartment", "#ForRentDaNang", "#ExpatDaNang",
            "#" + re.sub(r"\s+", "", listing.get("district", "DaNang"))]
    bed = listing.get("bedrooms")
    lines = [
        f"🏠 FOR RENT: {listing['title']}",
        f"📍 {listing.get('district', 'Da Nang')}, Da Nang" + (f" — {listing['address']}" if listing.get("address") else ""),
        f"💰 {fmt_usd(listing['price'])} / month",
        f"🛏 {bed if bed is not None else '-'} bedroom(s) · 🛁 {listing.get('bathrooms', '-')} bathroom(s)"
        + (f" · 📐 {listing['area']} m²" if listing.get("area") else ""),
        f"🌅 {VIEW_LABEL.get(listing.get('view', 'none'), '')}",
    ]
    extras = [x for x in [("Fully furnished" if listing.get("furnished") else None),
                          ("Pets allowed" if listing.get("pets") else None)] if x]
    if extras:
        lines.append("✅ " + " · ".join(extras))
    if listing.get("description"):
        lines += ["", listing["description"]]
    lines += ["", f"📩 Contact: {listing.get('contact') or site.get('phone') or 'message us'}"]
    if site.get("zalo"):
        lines.append(f"💬 Zalo: {site['zalo']}")
    if site.get("whatsapp"):
        lines.append(f"💬 WhatsApp: {site['whatsapp']}")
    lines += ["", "More homes in Da Nang: " + (site.get("website") or site.get("facebook") or ""), "", " ".join(tags)]
    return "\n".join(l for l in lines if l is not None).strip()


def post_to_page(page_id, token, image_bytes, caption):
    url = f"https://graph.facebook.com/{GRAPH_VERSION}/{page_id}/photos"
    r = requests.post(url, data={"message": caption, "access_token": token},
                      files={"source": ("listing.png", image_bytes, "image/png")}, timeout=60)
    if r.status_code != 200:
        raise RuntimeError(f"Facebook error {r.status_code}: {r.text[:300]}")
    return r.json().get("post_id") or r.json().get("id")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("listings_json")
    ap.add_argument("--post", action="store_true", help="really post to Facebook (default: dry run)")
    ap.add_argument("--limit", type=int, default=1, help="max new listings per run")
    ap.add_argument("--out", default="out")
    args = ap.parse_args()

    src = Path(args.listings_json)
    data = json.loads(src.read_text(encoding="utf-8"))
    listings = [x for x in data.get("listings", []) if x.get("live", True)]
    site = data.get("site", {})
    out = Path(args.out)
    out.mkdir(exist_ok=True)
    state_path = Path("posted.json")
    posted = set(json.loads(state_path.read_text())) if state_path.exists() else set()

    page_id = os.environ.get("FB_PAGE_ID")
    token = os.environ.get("FB_PAGE_TOKEN")
    if args.post and not (page_id and token):
        sys.exit("Set FB_PAGE_ID and FB_PAGE_TOKEN first. Nothing was posted.")

    new = [x for x in listings if x["id"] not in posted][: args.limit]
    if not new:
        print("No new live listings to post.")
        return
    for listing in new:
        print(f"Listing {listing['id']}: {listing['title']}")
        photos = [p for p in (load_photo(s, src.parent) for s in listing.get("photos", [])[:4]) if p]
        img = build_image(listing, photos)
        caption = build_caption(listing, site)
        png = out / f"{listing['id']}.png"
        img.save(png, "PNG", optimize=True)
        (out / f"{listing['id']}.txt").write_text(caption, encoding="utf-8")
        print(f"  image: {png}  caption: {len(caption)} chars")
        if args.post:
            buf = io.BytesIO()
            img.save(buf, "PNG")
            post_id = post_to_page(page_id, token, buf.getvalue(), caption)
            print(f"  posted to Facebook: {post_id}")
        else:
            print("  dry run: not posted")
        posted.add(listing["id"])
    if args.post:
        state_path.write_text(json.dumps(sorted(posted)))


if __name__ == "__main__":
    main()
