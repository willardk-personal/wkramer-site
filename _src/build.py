#!/usr/bin/env python3
"""Builds mac-mini.html and devices/*.html. Run from anywhere: python3 _src/build.py"""
import pathlib, html

ROOT = pathlib.Path(__file__).resolve().parent.parent
CHECKED = "November 23, 2026"
FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
         '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@100..125,500..800&family=IBM+Plex+Sans:wght@400;500;600&family=IBM+Plex+Mono:wght@400;500&display=swap">')


def page(path, title, desc, bus, hero, main, one=True, cur="mac-mini.html"):
    p = "../" if "/" in path else ""
    links = [("index.html", "Home"), ("mac-mini.html", "Mac mini setup"), ("macbook-pro.html", "Mac Work Book Pro"), ("dev-env.html", "Dev environment"), ("articles.html", "Articles")]
    nav = (f'<nav><a class="brand" href="{p}index.html">Willard Kramer</a>'
           + "".join(f'<a href="{p}{h}"{' aria-current="page"' if h == cur else ""}>{t}</a>' for h, t in links) + "</nav>")
    up = f'<a href="{p}{cur}">{dict(links)[cur]}</a>' if p else ""
    out = f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="{html.escape(desc, quote=True)}">
{FONTS}
<link rel="stylesheet" href="{p}site.css">
<link rel="icon" href="{p}favicon.svg" type="image/svg+xml">
</head><body class="b-{bus}" id="top">
<div class="mast{' one' if one else ''}"><div class="wrap">
{nav}
<div class="hero">
{hero}
</div></div></div>
<div class="wrap"><main>
{main}
</main>
<footer><p class="foot-nav"><a href="{p}index.html">Home</a>{up}<a href="#top">Back to top</a></p>Willard Kramer &middot; New York, NY &middot; <a href="mailto:willardk@gmail.com">willardk@gmail.com</a></footer>
</div></body></html>
'''
    f = ROOT / path
    f.parent.mkdir(exist_ok=True)
    f.write_text(out)
    print("wrote", path, len(out))


def table(head, rows, cls="", num=()):
    th = "".join(f'<th{" class=n" if i in num else ""}>{h}</th>' for i, h in enumerate(head or []))
    tr = "".join("<tr>" + "".join(f'<td{" class=n" if i in num else ""}>{c}</td>' for i, c in enumerate(r)) + "</tr>\n" for r in rows)
    thead = f"<thead><tr>{th}</tr></thead>" if head else ""
    return f'<div class="scroll"><table class="{cls}">{thead}<tbody>\n{tr}</tbody></table></div>'


def spec(rows):
    return table(None, rows, "spec")


def bars(rows, top=None):
    """rows: (label, small, write, read, bus). None skips a bar."""
    top = top or max(v for r in rows for v in r[2:4] if v)
    o = []
    for lab, small, w, r, bus in rows:
        t = ""
        for v, k, c in ((w, "write", "w"), (r, "read", "r")):
            if v:
                t += f'<div class="t {c}"><i style="width:{max(v / top * 82, .6):.1f}%"></i><span>{v:,} <em>MB/s {k}</em></span></div>'
            elif v is None:
                t += f'<div class="t {c}"><span><em>{k} not tested</em></span></div>'
        o.append(f'<div class="bar b-{bus}"><div class="lab">{lab}<small>{small}</small></div>{t}</div>')
    return '<div class="bars">' + "\n".join(o) + "</div>"


def path(hops):
    """hops: alternating ('node', title, sub, href|None|'me') and ('wire', label, bus)."""
    o = []
    for h in hops:
        if h[0] == "wire":
            o.append(f'<div class="wire b-{h[2]}"><span>{h[1]}</span><i></i></div>')
        else:
            _, t, s, href = h
            if href == "me":
                o.append(f'<div class="hop me"><b>{t}</b><span>{s}</span></div>')
            elif href:
                o.append(f'<a class="hop" href="{href}"><b>{t}</b><span>{s}</span></a>')
            else:
                o.append(f'<div class="hop"><b>{t}</b><span>{s}</span></div>')
    return '<div class="path" aria-label="Signal path from the Mac mini">' + "".join(o) + "</div>"


def stats(items):
    return '<div class="stats">' + "".join(f'<div class="stat"><b>{v}<small>{u}</small></b><span>{l}</span></div>' for v, u, l in items) + "</div>"


def sec(title, *body):
    return f"<section><h2>{title}</h2>\n" + "\n".join(body) + "\n</section>"


def notes(items):
    return '<ul class="notes">' + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


MINI = ("node", "Mac mini M6", "Mac18,5", "../mac-mini.html")
DOCK = ("node", "Wavlink dock", "WL-UTD58", "wavlink-dock.html")
UPLINK = ("wire", "40 Gb/s · R2", "tb")

D = []  # device pages, in pager order

# ---------------------------------------------------------------- Wavlink
D.append(dict(
    slug="wavlink-dock", checked="December 22, 2026", name="Wavlink WL-UTD58", em="Thunderbolt 5 dock", group="Dock", bus="tb", spd="40 Gb/s uplink",
    card="Self-powered Thunderbolt 5 dock. Carries both NVMe drives, the 8 TB mirror drive, a LAN adapter and the Blu-ray burner on one cable.",
    lede="The one cable that carries almost everything. A self-powered Thunderbolt 5 dock on the mini's port R2, with both drive enclosures on two of its Thunderbolt ports and the 8 TB mirror drive on its USB side.",
    path=[MINI, UPLINK, ("node", "Wavlink WL-UTD58", "USB4 v2 mode · fw 64.64", "me")],
    stats=[("40", "Gb/s", "link to the mini"), ("~4.0", "GB/s", "combined drive ceiling"), ("3.8", "GB/s", "DATA read, alone"), ("5", "", "devices it serves")],
    body=[
        sec("What it is", spec([
            ("Model", "Wavlink WL-UTD58 Rev.b Thunderbolt 5 Dock"),
            ("Reported vendor", 'Winstars Technology Limited <span class="mono">(vendor 0x2629, device 0xD59, rev 3)</span>'),
            ("Firmware", "64.64, port controllers 1.11.0"),
            ("Link to the mini", "40 Gb/s in USB4 v2 mode, on Thunderbolt port R2 (R4 until November 16)"),
            ("Power", "Its own power supply. It does not draw from the mini."),
            ("Downstream Thunderbolt", "3 ports, 40 Gb/s each. One of them is the front 30 W USB-C port."),
            ("USB 3 side", 'Intel hub <span class="mono">8087:5787</span> at 10 Gb/s, feeding Parade hubs <span class="mono">1da0:5512</span>'),
            ("USB 2 side", 'Fresco Logic hub <span class="mono">1d5c:5801</span>, feeding Parade hubs <span class="mono">1da0:551d</span>'),
            ("Dock controller", 'Infineon management device <span class="mono">2629:0d59</span>'),
        ]),
            '<p class="note-t">It is a Thunderbolt 5 dock, but the mini\'s ports are Thunderbolt 4, so the link runs at 40 Gb/s. That is the top speed the mini offers.</p>'),
        sec("What is plugged into it", table(["Dock port", "Device", "Link", "Carried by"], [
            ("Thunderbolt", '<a href="media.html">Media</a> · Crucial P310 in an ACASIS enclosure (since December 12)', "40 Gb/s", "Thunderbolt"),
            ("Thunderbolt", '<a href="data.html">DATA</a> · Samsung 990 PRO in a Mokin enclosure', "40 Gb/s USB4", "Thunderbolt"),
            ("Thunderbolt (front, 30 W)", "Free", "—", "—"),
            ("USB-A", '<a href="mirror-drive.html">Mirror drive</a> · Seagate Expansion Desk 8 TB, on its own power supply', "5 Gb/s", "USB 3 hub"),
            ("USB 3 hub", '<a href="lan-adapter.html">Realtek 2.5G LAN</a>', "5 Gb/s", "USB 3 hub"),
            ("USB 2 side", '<a href="blu-ray.html">Blu-ray burner</a>', "480 Mb/s", "USB 2 hub"),
        ]),
            '<p class="note-t">The dock\'s four USB-A ports are rated 10 Gb/s each, but everything USB shares one 10 Gb/s link inside the dock: the mirror drive, the LAN adapter and the Blu-ray burner. The front 30 W port is free since December 22, when the <a href="mirror-drive.html">mirror drive</a> moved from it to a USB-A port. Until December 18 that port was the charging spot for the iPad mini or iPhone, which picked its full 30 W (15 V / 2 A over USB-C PD). The Scratch Disk spent December 17 and 18 on the mini\'s own front USB-C port, came back to this hub on the evening of December 18 so one front port stays free, and on December 20 left for a USB hub on the mini\'s front port, beside SSD BACKUP; the Backup hard drive, back on this hub briefly, was retired on December 18.</p>'),
        sec("One shared uplink", '<p>Everything behind the dock shares the single 40 Gb/s link to the mini. Run alone, DATA reads about 3.8 GB/s, and Media about 3.2 GB/s in its current ACASIS enclosure. Run together, the two split a ceiling of about 4 GB/s.</p>',
            bars([
                ("DATA alone", "990 PRO", 3669, 3835, "tb"),
                ("Media alone", "P310", 2972, 3816, "tb"),
                ("DATA, both at once", "990 PRO", 2232, 2011, "tb"),
                ("Media, both at once", "P310", 1788, 2008, "tb"),
                ("Dock total", "two drives together", 4021, 4019, "tb"),
            ]),
            '<p class="note-t">fio, 8 GB direct I/O, median of three, November 23, 2026, when Media was still in its Mokin enclosure (alone in the ACASIS since December 12: 2,534 MB/s write, 3,162 read). No errors. With no display on it, the dock has topped out near 4 GB/s in every run: 4006 MB/s write and 4020 read on November 22, 4055 and 4059 on November 20 with the Scratch Disk added, and 3770 and 3870 on November 7.</p>'),
        sec("Why the dock is here", '<p>The mini runs one bus-powered NVMe enclosure reliably, not two. On October 19 I tried every arrangement of the two enclosures on the mini\'s own ports:</p>',
            table(["Setup", "Result"], [
                ("Mokin first, ACASIS second", "ACASIS fell back to USB 10 Gb/s and its drive ran at about 950 MB/s. A new cable and a reboot did not help."),
                ("ACASIS first, Mokin second", "ACASIS came up at 40 Gb/s. The Mokin's drive failed to attach, mounted unwritable, then dropped."),
                ("Mokin alone", "Stable at 40 Gb/s."),
            ]),
            '<p>Whichever enclosure connected second lost. Each port supplies about 15 W of bus power, and that is the likely cause, though the logs cannot prove it: no PCIe or NVMe errors, and the overcurrent counters stayed at 0. A dock with its own power supply fixes it. Both enclosures run behind the Wavlink at 40 Gb/s with no drops. Since December 12 they are Media\'s ACASIS and DATA\'s Mokin. Only during a one-day trial, November 22 to 23, did DATA run from the mini\'s own port.</p>'),
        sec("Keep monitors off it", '<p>DisplayPort video reserves outbound Thunderbolt bandwidth, the same direction drive writes use. With the main KTC (1440p at 180 Hz) on the dock, Media\'s writes capped near 1.5 GB/s; with no display on it they reach about 3 GB/s. Reads were barely affected. From November 22 to 23 the main monitor ran through the dock to free a port for DATA. That trial was undone after the screen stayed dark following a restart, cause not found. Both monitors plug into the mini directly.</p>'),
    ]))

# ---------------------------------------------------------------- Media
D.append(dict(
    slug="media", checked="December 18, 2026", name="Media", em="Crucial P310 2 TB", group="Storage", bus="tb", spd="40 Gb/s · Gen3 x4",
    card="Crucial P310 2 TB in an ACASIS enclosure with a fan. The Plex and Apple TV streaming source.",
    lede="The streaming library. A Crucial P310 2 TB NVMe drive in an ACASIS TBU405Pro enclosure with a fan, behind the Wavlink dock. It moved there from a fanless Mokin USB4 enclosure on December 12, after reaching 77 °C the night before.",
    path=[MINI, UPLINK, DOCK, ("wire", "40 Gb/s", "tb"), ("node", "ACASIS enclosure", "TBU405Pro, with a fan", None), ("wire", "PCIe Gen3 x4", "tb"), ("node", "Crucial P310 2 TB", "volume Media", "me")],
    stats=[("3,162", "MB/s", "read, alone"), ("2,534", "MB/s", "write, alone"), ("1.21", "TB", "used of 2 TB"), ("30", "°C", "idle")],
    body=[
        sec("The drive and its enclosure", spec([
            ("Drive", 'Crucial P310 2 TB <span class="mono">(CT2000P310SSD8)</span>, QLC flash, firmware VACR011'),
            ("Drive link", "PCIe Gen3, 4 lanes, 8 GT/s, the ACASIS limit (Gen4 in the Mokin)"),
            ("Enclosure", "ACASIS TBU405Pro, with a fan, since December 12. Before that a fanless Mokin USB4 enclosure (ASMedia 246x, firmware 4b.29), now a spare."),
            ("Enclosure link", "40 Gb/s, on the Wavlink Thunderbolt port the Mokin used"),
            ("Volume", "Media (APFS), formerly EXTERNAL-2TB. 1.21 TB used of 2.0 TB (December 18)."),
            ("Job", "Source for Plex and Apple TV streaming. A 4K remux needs about 12 MB/s."),
        ])),
        sec("Measured speed", bars([
            ("ACASIS, behind the dock", "Dec 12, 8 GB, alone", 2534, 3162, "tb"),
            ("Mokin, direct on the mini", "Nov 6, 4 GB", 3210, 3845, "tb"),
            ("Mokin, behind the dock", "Nov 23, 8 GB, alone", 2972, 3816, "tb"),
            ("Behind the dock", "Nov 23, DATA busy too", 1788, 2008, "tb"),
            ("With the main display on the dock", "Nov 22 trial, alone", 1481, 3608, "tb"),
            ("Sustained write", "after the cache fills", 900, 0, "tb"),
        ]),
            '<p class="note-t">fio with direct I/O, median of three. In the ACASIS on December 12: random 4k reads at 108k operations per second at queue depth 32 and 9.9k at queue depth 1. In the Mokin, random 4k at queue depth 32 (70% read): 55k read and 23k write operations per second with the drive cool (November 22).</p>',
            '<p>The ACASIS reaches the drive at PCIe Gen3, so it reads about 17% slower and writes about 15% slower than in the Mokin. Streaming needs about 12 MB/s per 4K remux, so that loss doesn\'t matter here.</p>',
            '<p>Short writes land in a fast cache at about 3 GB/s. Once the cache fills, writes settle near 0.9 GB/s, which is the limit of QLC flash. Reads are not affected. During the November 22 trial, with the main display on the dock, writes arrived at no more than about 1.5 GB/s.</p>'),
        sec("Heat", '<p>The drive reached 77 °C again on the night of December 11 in the fanless Mokin, so on December 12 it moved to the ACASIS, which has a fan. There it sat at 30 °C idle and went from 31 to 34 °C in the speed test. That run was short, so it is not a long-write test.</p><p>In the Mokin, which has no fan, the drive sat at 43 to 55 °C in normal use. It reached 70 °C after about 400 GB of nonstop writes, and 77 °C in a stress test that pushed about 560 GB of I/O in 8 minutes. It never throttled. In the November 23 load test it went from 55 to 61 °C. A longer retest on November 22 peaked at 77 °C, with no errors or drops. The critical limit is 85 °C. A heatsink or some airflow would help on very long runs.</p>'),
        sec("Health", spec([
            ("Wear", "0% used, 100% spare"),
            ("Written", "8.16 TB"),
            ("Unsafe shutdowns", "59"),
            ("Media errors", "0"),
        ]),
            '<p class="note-t">From smartctl, December 12, 2026. On November 23: 7.26 TB written, 11.9 TB read, 1,151 hours, 56 unsafe shutdowns, SMART status passed. It was pulled while mounted during the November 22 swap, and verified clean afterwards. Most of the unsafe shutdowns come from unplugging without ejecting during the October troubleshooting. Eject first.</p>'),
    ]))

# ---------------------------------------------------------------- DATA
D.append(dict(
    slug="data", checked="December 18, 2026", name="DATA", em="Samsung 990 PRO 1 TB", group="Storage", bus="tb", spd="40 Gb/s · Gen4 x4",
    card="Samsung 990 PRO 1 TB in a fanless Mokin USB4 enclosure. The fastest drive here for small random work.",
    lede="The working drive. A Samsung 990 PRO 1 TB in a fanless Mokin USB4 enclosure, on a dock port next to Media's ACASIS. FileVault-encrypted since December 11. It moved there from an ACASIS Thunderbolt 3 enclosure on November 13, and spent November 22 to 23 on the mini's own port R4.",
    path=[MINI, UPLINK, DOCK, ("wire", "40 Gb/s USB4", "tb"), ("node", "Mokin enclosure", "ASMedia 246x", None), ("wire", "PCIe Gen4 x4", "tb"), ("node", "990 PRO 1 TB", "volume DATA", "me")],
    stats=[("3,830", "MB/s", "read, alone"), ("3,652", "MB/s", "write, alone"), ("151k", "IOPS", "random 4k read"), ("39", "°C", "idle")],
    body=[
        sec("The drive and its enclosure", spec([
            ("Drive", "Samsung SSD 990 PRO 1 TB, firmware 3B2QJXD7"),
            ("Drive link", "PCIe Gen4, 4 lanes, 16 GT/s, the drive's full link"),
            ("Enclosure", "Mokin USB4 enclosure, fanless. Until November 13 an ACASIS TBU405Pro (Thunderbolt 3), which holds Media since December 12."),
            ("Enclosure chip", 'ASMedia 246x <span class="mono">(device 0x2463)</span>, firmware 53.26'),
            ("Enclosure link", "40 Gb/s USB4, on a Wavlink Thunderbolt port next to Media, on the dock's power. On the mini's port R4 from November 22 to 23."),
            ("Volume", "DATA (APFS, FileVault-encrypted since December 11), formerly SAMSUNG SSD. 188 GB used of 1.0 TB (December 18)."),
            ("History", "Came over from the MacBook Pro."),
        ])),
        sec("Measured speed", bars([
            ("Encrypted, behind the dock", "Dec 11, 8 GB, alone", 3652, 3830, "tb"),
            ("Mokin, behind the dock", "Nov 23, 8 GB, alone", 3669, 3835, "tb"),
            ("Mokin, behind the dock", "Nov 23, Media busy too", 2232, 2011, "tb"),
            ("Mokin, on the mini's R4", "Nov 22 trial, alone", 3677, 3861, "tb"),
            ("Mokin, on the mini's R4", "Nov 22 trial, Media busy too", 3658, 3861, "tb"),
            ("Sustained write", "Nov 13, 3 minutes nonstop", 3674, 0, "tb"),
            ("ACASIS, behind the dock", "Nov 11, 8 GB, alone", 2930, 3170, "tb"),
        ], 3861),
            '<p>Encryption finished on December 11 at about 3.6% a minute while the drive was mounted. The test right after it, against the same test on November 28: sequential speed unchanged (3,652 MB/s write and 3,830 read, against 3,672 and 3,828), random 4k reads at queue depth 32 down 15% (151k operations per second, against 178k), and at queue depth 1 down 4% (16.3k, against 17.0k).</p>',
            '<p class="note-t">fio with direct I/O. Random 4k at queue depth 32 (70% read): 112k read and 48k write operations per second on November 20, the same as in the ACASIS. That is more than twice the internal SSD (43k and 18k) in the same test. On November 13, the first day in the Mokin, it measured 3,660 MB/s write and 3,831 read. A retest that evening, after the move to the 15 W port, gave 3,490 MB/s write and 3,624 read. Media, which did not move, dropped by the same 5%, so that is run-to-run spread, not the port.</p>'),
        sec("Heat", '<p>The Mokin has no fan. Its thermal pad presses the drive against the aluminum case, which works as the heatsink, so the case feels warm in use. The 3-minute sustained write rewrote a 64 GB file, 661 GB in all, at a steady 3,674 MB/s. The drive went from 31 to 42 °C, far below where it would slow down.</p>'),
        sec("Thunderbolt 3 against USB4", table(["Standard", "Speed", "In this setup"], [
            ("Thunderbolt 3 (2015)", "40 Gb/s", "The ACASIS enclosure DATA used until November 13, and Media since December 12"),
            ("USB4 (2019)", "20 or 40 Gb/s", 'The Mokin enclosure holding DATA (and <a href="media.html">Media</a> until December 12)'),
            ("Thunderbolt 4 (2020)", "40 Gb/s", "The mini's three back ports"),
            ("Thunderbolt 5 (2024)", "80 or 120 Gb/s", 'The <a href="wavlink-dock.html">Wavlink dock</a>, held to 40 Gb/s by the mini'),
        ]),
            '<p>Both enclosures hold a 40 Gb/s link. The difference is inside. The ACASIS Thunderbolt 3 chip reached the 990 PRO at PCIe Gen3, about 3.2 GB/s. The Mokin\'s USB4 chip runs it at Gen4, so reads rose from 3,170 to 3,831 MB/s and writes from 2,930 to 3,660 MB/s. About 3.8 GB/s is the most any enclosure gets on the mini\'s 40 Gb/s ports. Neither enclosure would get faster on a Thunderbolt 5 port.</p>'),
        sec("Health", spec([
            ("Wear", "0% used, 100% spare"),
            ("Written / read", "3.71 TB / 1.92 TB"),
            ("Power-on time", "942 hours, 140 power cycles"),
            ("Unsafe shutdowns", "72 (December 11)"),
            ("Media errors", "0"),
        ]),
            '<p class="note-t">From smartctl, November 23, 2026 (SMART status passed); unsafe shutdowns and errors re-read December 11. The count went from 58 to 61 when the drive was moved on November 10, to 63 with the enclosure swap on November 13, and to 68 by November 15, which included a forced restart. It read 70 after the November 22 swap and was unchanged on November 23. Eject before unplugging.</p>'),
    ]))

# ---------------------------------------------------------------- SSD BACKUP
D.append(dict(
    slug="ssd-backup", checked="December 20, 2026", name="SSD BACKUP", em="WD Green SN350 2 TB", group="Storage", bus="usb", spd="10 Gb/s USB",
    card="WD Green SN350 2 TB in a Fanxiang USB enclosure with a status screen, on a USB hub on the mini's front port. The only Time Machine disk, internal drive only.",
    lede="The Time Machine disk. A WD Green SN350 2 TB in a Fanxiang USB enclosure, on a small UGREEN USB hub on the mini's own front USB-C port, outside the dock. The Scratch Disk shares the hub. Since December 18 it is the only destination and backs up just the internal drive. The enclosure's small screen shows the drive's temperature and health.",
    path=[MINI, ("wire", "front USB-C · 10 Gb/s", "usb"), ("node", "UGREEN USB hub", "Genesys 05e3:0625", None), ("wire", "10 Gb/s", "usb"), ("node", "Fanxiang enclosure", "Realtek RTL9210", None), ("wire", "NVMe", "usb"), ("node", "WD Green SN350 2 TB", "volume SSD BACKUP", "me")],
    stats=[("778", "MB/s", "read"), ("114", "GB", "used of 2 TB"), ("44", "°C", "on its screen"), ("100", "%", "health")],
    body=[
        sec("The drive and its enclosure", spec([
            ("Drive", "WD Green SN350 2 TB, PCIe Gen3, QLC flash, no DRAM cache"),
            ("Enclosure", 'Fanxiang USB enclosure with a status screen, Realtek RTL9210 bridge <span class="mono">(0bda:9210)</span>. A UGREEN enclosure until late November.'),
            ("Link", "USB 10 Gb/s, the most the front port, the hub and the enclosure all offer"),
            ("Where", 'A UGREEN USB hub <span class="mono">(Genesys 05e3:0625, 0x02210000)</span> on one of the mini\'s two front USB-C ports, since December 20; this drive is <span class="mono">0x02212000</span>. The <a href="scratch-disk.html">Scratch Disk</a> shares the hub and its 10 Gb/s link. The other front port is kept free for whatever needs plugging in. The hub has an HDMI port, which does nothing here: the front ports carry no video.'),
            ("Volume", "SSD BACKUP (case-sensitive APFS, encrypted). 114 GB used, 1.9 TB free (December 18)."),
            ("Job", 'The only Time Machine destination since December 18, hourly, internal drive only. <a href="media.html">Media</a> and <a href="data.html">DATA</a> are excluded; the <a href="mirror-drive.html">mirror drive</a> copies them every night.'),
        ])),
        sec("Measured speed", bars([
            ("Behind the USB hub, a 1.6 GB file", "Dec 20", None, 778, "usb"),
            ("Alone", "Nov 20, 8 GB read", None, 866, "usb"),
            ("Alone", "Nov 11, 8 GB read", None, 860, "usb"),
            ("Alone, a movie file", "Nov 30, Fanxiang", None, 767, "usb"),
            ("While the dock is busy", "Nov 11", None, 870, "usb"),
        ], 1250),
            '<p class="note-t">Time Machine blocks ordinary writes to its destination, so this drive was tested read-only on an existing file. The bar scale ends at 1,250 MB/s, the ceiling of a 10 Gb/s USB link. On November 20 the first read after a backup gave only 562 MB/s, then 829, 868 and 864; the bar is the average of the last two. Random 4k reads at queue depth 32: 40k per second. On November 30, in the Fanxiang, a movie file inside the backup read at 684 to 767 MB/s. That is a different file, so not like for like. On December 20, behind the USB hub, a 1.6 GB file in the backup read at 778 MB/s at queue depth 32 (661 at depth 1), steady over three passes, so the hub costs it nothing that shows.</p>',
            '<p>Because it is on the mini\'s own port, it does not share the dock\'s link. On November 11 it held 870 MB/s while the three drives then on the dock ran flat out.</p>'),
        sec("A fresh start, December 18", '<p>Until December 18 there were two Time Machine disks, this one and the <a href="backup-hdd.html">Backup hard drive</a>, taking turns, and both backed up Media as well. Media filled this drive to 93%, so it was already deleting its oldest backups. With Media excluded, it was erased and added back as the only destination. The first backup, 206.5 GB as Time Machine counts it, took 107 GB on disk and finished at 16:37. With about 1.9 TB free, Time Machine keeps hourly backups for a day, daily ones for a month and weekly ones after that, which should reach back years.</p>'
            '<p class="note-t">The erase took about four minutes. The drive has no DRAM cache, so erasing it over USB is slow. During the first backup, Time Machine\'s per-file work on the fast cores was the limit, not the drive or the 10 Gb/s link.</p>'),
        sec("Things to know", notes([
            "QLC flash with no DRAM: a large first backup slows once the drive's cache fills. Later backups are small and quick.",
            "Keep 15 to 20% free so the drive has room to work.",
            "macOS cannot read the drive's SMART data through the USB bridge. The Fanxiang's screen fills the gap: on November 30 it showed 44 °C, health 100%, 1.51 TB written in all, and about 1.8 W of power.",
        ])),
    ]))

# ---------------------------------------------------------------- Mirror drive
D.append(dict(
    slug="mirror-drive", checked="December 22, 2026", name="Mirror drive", em="Seagate Expansion Desk 8 TB", group="Storage", bus="usb5", spd="5 Gb/s USB",
    card="Seagate Expansion Desk 8 TB hard drive with its own power supply, on the dock. Nightly copies of Media, the home folder and DATA.",
    lede="The second copy of what Time Machine leaves out. A Seagate Expansion Desk 8 TB hard drive on the Wavlink dock, with its own power supply, filled every night at 03:30 by a mirror script. Set up December 20, 2026.",
    path=[MINI, UPLINK, DOCK, ("wire", "USB-A · 5 Gb/s", "usb5"), ("node", "Seagate Expansion Desk 8 TB", "three mirror volumes", "me")],
    stats=[("174", "MB/s", "read, mirrored files"), ("68", "MB/s", "write"), ("1.64", "TB", "used of 8 TB"), ("03:30", "", "every night")],
    body=[
        sec("The drive", spec([
            ("Drive", 'Seagate Expansion Desk 8 TB desktop hard drive <span class="mono">(0bc2:20aa)</span>'),
            ("Power", "Its own power supply. It does not run on the dock's power."),
            ("Recording", "SMR (shingled). The USB bridge hides the model number of the drive inside."),
            ("Link", 'USB 5 Gb/s on a USB-A port of the <a href="wavlink-dock.html">Wavlink dock</a>, since December 22 <span class="mono">(0x01241000)</span>. It shares the dock\'s one 10 Gb/s USB link with the LAN adapter and the Blu-ray burner'),
            ("Layout", "One APFS container with three case-insensitive, FileVault-encrypted volumes sharing its space. 6.36 TB still free."),
            ("Job", "Nightly copies, not Time Machine"),
        ])),
        sec("The three volumes", table(["Volume", "Copy of", "Used", "Limit"], [
            ("Media Mirror", '<a href="media.html">Media</a>', "1.40 TB", "none"),
            ("Home Mirror", "The home folder, with the Photos and Music libraries", "46 GB", "none"),
            ("DATA Mirror", '<a href="data.html">DATA</a>, with the Parallels and UTM VMs', "193 GB", "none"),
        ], num=(2, 3)),
            '<p class="note-t">Used space December 22, 2026.</p>'),
        sec("How it runs", '<p>A launchd job runs a mirror script at 03:30. It goes through a small helper app, Nightly Mirror.app, that has access only to the folders it copies, not Full Disk Access. Files deleted or replaced at the source are kept for 30 days in each mirror\'s <span class="mono">.deleted</span> folder. The home copy leaves out caches and the app data macOS protects (Mail, Messages, Safari, Contacts, app containers, the Chrome profile); <a href="ssd-backup.html">Time Machine</a> covers those. The VMs are copied in a second pass and skipped for the night if their files are open.</p>'
            '<p>The first full copy ran overnight on December 20 to 21 and took 3 hours 45 minutes, 3 hours 2 minutes of it Media: 1.21 TB at an average of 111 MB/s. The next morning every file on Media and DATA was read back and compared by checksum: no differences, nothing missing, no read errors. A night with little to copy takes about 3 minutes.</p>'),
        sec("Measured speed", bars([
            ("Mirrored files", "Dec 22, read-only, alone", None, 174, "usb5"),
            ("New 8 GB test file", "Dec 22, alone", 68, 84, "usb5"),
        ], 625),
            '<p class="note-t">fio, 8 GB direct I/O, no errors. Mirrored files: median of three large files already on the drive. Test file: median of three passes, written and read straight back, which this drive does much more slowly. Both ran on the dock\'s front port. On the USB-A port it uses now, one of the same files read slightly faster than it did there, and data written and read back with checksums matched. The bar scale ends at 625 MB/s, the ceiling of a 5 Gb/s USB link. Random 4k reads: 246 per second at queue depth 32, 98 at queue depth 1. Slow next to the SSDs, as a hard drive is, and fine for a nightly copy.</p>'),
        sec("Things to know", notes([
            "An SMR drive can slow down on long writes once its cache fills. The nightly copies are usually small, so it rarely matters here.",
            "It has its own power supply, but its data runs through the dock, so it goes offline if the dock disconnects. Eject it before unplugging.",
            'The <a href="backup-hdd.html">Backup hard drive</a> is kept unplugged as an archive.',
        ])),
    ]))

# ---------------------------------------------------------------- Backup HDD
D.append(dict(
    slug="backup-hdd", checked="December 18, 2026", name="Backup", em="WD Elements 4 TB · archive", group="Storage", bus="usb5", spd="Archive · unplugged",
    card="WD Elements 4 TB hard drive. Retired from Time Machine on December 18 and kept unplugged, with its history from September 26.",
    lede="The archive. A WD Elements 4 TB hard drive that was a Time Machine disk from September 26 to December 18, 2026. It is no longer a destination and stays unplugged, holding that history, Media included.",
    path=[MINI, ("wire", "unplugged · was 5 Gb/s USB", "usb5"), ("node", "WD Elements 4 TB", "volume Backup · archive", "me")],
    stats=[("65–71", "MB/s", "read, Nov 30"), ("3.2", "TB", "used of 4 TB"), ("Sep 26", "", "oldest backup")],
    body=[
        sec("The drive", spec([
            ("Drive", 'WD Elements 4 TB portable hard drive <span class="mono">(1058:2621)</span>'),
            ("Link", "USB 5 Gb/s, bus-powered"),
            ("Where", "Unplugged since December 18. It was on the mini's second front USB-C port from late November, then briefly back on the Wavlink's USB hub."),
            ("Volume", "Backup (APFS, encrypted). 3.2 TB used, 429 GB free when retired."),
            ("Job", "Archive of Time Machine backups from September 26 to December 18, 2026. Later, the offsite copy."),
        ])),
        sec("Restoring from it", '<p>Removing it as a destination left every backup on it. To use it, plug it in and Option-click the Time Machine menu, then choose Browse Other Backup Disks; Finder can also open its backups like folders, and Migration Assistant can restore a whole Mac from it. Don\'t add it back as a destination: Time Machine would start thinning its oldest backups for space and go back to alternating with <a href="ssd-backup.html">SSD BACKUP</a>. Its password is in the keychain; keep a copy somewhere else too.</p>'),
        sec("Measured speed", '<p>On November 30 a movie file inside the backup read at 65 to 71 MB/s, 45 at queue depth 1. Reads measured 89 to 98 MB/s on November 6, on a different file; a hard drive\'s speed depends on where a file sits. That is normal for a portable hard drive, and far below what its 5 Gb/s link could carry. Time Machine blocks ordinary writes, so writes were not tested.</p>'),
        sec("Things to know", notes([
            "As a Time Machine disk it was slow, and taking turns with SSD BACKUP kept the rotation uneven, so it was retired.",
            'Media, the home folder and DATA now get a nightly copy on the <a href="mirror-drive.html">mirror drive</a>.',
        ])),
    ]))

# ---------------------------------------------------------------- Scratch Disk
D.append(dict(
    slug="scratch-disk", checked="December 20, 2026", name="Scratch Disk", em="KingSpec 512 GB", group="Storage", bus="usb", spd="10 Gb/s USB",
    card="KingSpec 512 GB NVMe in a UGREEN USB enclosure, on a USB hub on the mini's front port. Claude's working space: 1004 MB/s write, 917 read.",
    lede="Working space. A KingSpec 512 GB NVMe drive in a UGREEN USB enclosure, on a small UGREEN USB hub on the mini's front USB-C port since December 20, beside SSD BACKUP, so the other front port stays free. It holds Claude's temporary files, scripts and test results.",
    path=[MINI, ("wire", "front USB-C · 10 Gb/s", "usb"), ("node", "UGREEN USB hub", "Genesys 05e3:0625", None), ("wire", "10 Gb/s", "usb"), ("node", "UGREEN enclosure", "Realtek RTL9210", None), ("wire", "NVMe", "usb"), ("node", "KingSpec 512 GB", "volume Scratch Disk", "me")],
    stats=[("1004", "MB/s", "write"), ("917", "MB/s", "read"), ("40.7k", "IOPS", "random 4k read"), ("15", "GB", "used of 512 GB")],
    body=[
        sec("The drive and its enclosure", spec([
            ("Drive", 'KingSpec 512 GB M.2 NVMe, PCIe Gen3 x4, 2280. The bridge reports it as "NE-512 2280".'),
            ("Enclosure", 'UGREEN USB enclosure, Realtek RTL9210 bridge <span class="mono">(0bda:9210, firmware 0x2001)</span>. It was in a Fanxiang from December 2 to 17.'),
            ("Link", "USB 10 Gb/s"),
            ("Where", 'A UGREEN USB hub <span class="mono">(Genesys 05e3:0625)</span> on one of the mini\'s front USB-C ports, since December 20; this drive is <span class="mono">0x02211000</span>. <a href="ssd-backup.html">SSD BACKUP</a> shares the hub and its 10 Gb/s link; the other front port is kept free. On the Wavlink dock\'s USB hub December 18 to 20, on the mini\'s front port December 17 to 18, and before that on the dock\'s Intel-hub port, which the mirror drive took.'),
            ("Volume", "Scratch Disk (APFS, owners disabled). 15 GB used of 512 GB (December 20)."),
            ("History", 'The second of two identical KingSpecs, the mini\'s Scratch Disk since November 28. The first one went to the <a href="../macbook/scratch-disk.html">MacBook\'s Ivanky dock</a> on November 27.'),
        ])),
        sec("Measured speed", bars([
            ("UGREEN, USB hub on the mini's front USB-C", "Dec 20, current", 1004, 917, "usb"),
            ("UGREEN, mini front USB-C, no hub", "Dec 20", 1028, 979, "usb"),
            ("UGREEN, dock USB hub, one Parade hub down", "Dec 18", 961, 690, "usb"),
            ("UGREEN, mini front USB-C", "Dec 17", 1025, 957, "usb"),
            ("Fanxiang, same front port", "Dec 17, reads capped", 1032, 332, "usb"),
            ("Fanxiang, dock Intel-hub port", "Dec 2", 976, 900, "usb"),
            ("UGREEN, same port", "Nov 28", 976, 849, "usb"),
            ("UGREEN, mini front USB-C", "Nov 28", 1032, 985, "usb"),
            ("UGREEN, dock orange USB-A", "Nov 28, two Parade hubs down", 953, 271, "usb"),
        ], 1250),
            '<p class="note-t">fio, 8 GB direct I/O, median of three. The bar scale ends at 1,250 MB/s, the ceiling of a 10 Gb/s USB link. No errors in any run.</p>',
            table(["Small random I/O", "Front-port hub, Dec 20", "Dock hub, Dec 18", "Front port, Dec 17"], [
                ("4k read, queue depth 32", "40.7k IOPS", "39.9k IOPS", "40.4k IOPS"),
                ("4k read, queue depth 1", "5.9k IOPS", "5.3k IOPS", "5.7k IOPS"),
                ("4k 70/30 mix, queue depth 32", "14.6k / 6.3k IOPS", "14.1k / 6.1k IOPS", "14.8k / 6.4k IOPS"),
            ]),
            '<p>On December 17 it moved to the mini\'s front port, the fastest spot, to free the dock\'s 30 W port for the mirror drive. In its Fanxiang there, reads stuck near 330 MB/s on every pass, in either plug orientation, while writes were fine. In the older UGREEN (a different firmware on the same Realtek chip) the same port read at full speed, and SSD BACKUP\'s Fanxiang also reads at full speed on the other front port. So the cap came from the Fanxiang\'s firmware on that one port, not the port or the drive. On the dock\'s orange USB-A ports, two hubs down, reads stuck near 270 MB/s.</p>',
            '<p>On the evening of December 18 it went back to the dock, one Parade hub down, to keep a front USB-C port free. Writes barely moved (961 MB/s against 1,025); reads dropped about 28% (690 against 957), from sharing the dock\'s one 10 Gb/s USB link and the extra hub hop. Plenty for rips and encodes.</p>',
            '<p>On December 20 it moved to a small UGREEN USB hub on the mini\'s front port, beside SSD BACKUP, which keeps the other front port free and gets most of the speed back. Straight on the port that morning it read 1,028 / 979 MB/s; behind the hub, 1,004 / 917, about 2% and 6% less. The two drives share the hub\'s 10 Gb/s link, so they only slow each other when both are busy, and SSD BACKUP is mostly idle between short hourly backups.</p>'),
        sec("Health", spec([
            ("Temperature", "51 °C, just after the speed test"),
            ("Health", "100%"),
            ("Written", "1.58 TB in all"),
            ("Power", "4.92 V at 0.144 A, about 0.7 W"),
        ]),
            '<p class="note-t">Read off the Fanxiang\'s screen, December 2, 2026. The UGREEN has no screen, and macOS cannot read SMART data through the USB bridge.</p>'),
    ]))

# ---------------------------------------------------------------- KTC
D.append(dict(
    slug="ktc-h24t7", name="KTC H24T7", em="main display", group="Displays", bus="dp", spd="DisplayPort · 180 Hz",
    card="24-inch 1440p Fast IPS at 180 Hz with VRR, on DisplayPort straight from the mini.",
    lede="The main display. A 24-inch 1440p Fast IPS panel at 180 Hz, on the right of the desk, on DisplayPort end to end from the mini's port R4.",
    path=[MINI, ("wire", "R4 · USB-C to DP", "dp"), ("node", "USB-C to DP cable", "4 lanes · HBR3", None), ("wire", "DisplayPort", "dp"), ("node", "KTC H24T7", "1440p · 180 Hz · VRR", "me")],
    stats=[("180", "Hz", "refresh, with VRR"), ("2560×1440", "", "panel"), ("400", "nits", "HDR400"), ("~95", "%", "DCI-P3")],
    body=[
        sec("The panel", spec([
            ("Panel", "24-inch Fast IPS, 2560×1440"),
            ("Refresh", "180 Hz, 185 Hz overclocked, variable refresh"),
            ("Brightness", "400 nits, HDR400"),
            ("Color", '8-bit plus FRC (sold as "10-bit"), about 95% DCI-P3 wide gamut'),
            ("Contrast", "1000:1"),
        ])),
        sec("How it is connected", spec([
            ("Port", "Mac mini Thunderbolt port R4. Through the Wavlink dock from November 22 to 23."),
            ("Cable", "USB-C to DisplayPort"),
            ("Signal", "DisplayPort alt mode, 4 lanes at HBR3, no compression (no DSC)"),
            ("Running at", "Looks like 2560×1440 in HiDPI (5120×2880 backing) at 180 Hz, VRR 50 to 180 Hz"),
            ("Color", "RGB Full, 10-bit, with its own H24T7 color profile"),
            ("Role", "Main display"),
        ])),
        sec("Things to know", notes([
            'Keep it off the <a href="wavlink-dock.html">Wavlink dock</a>. From November 22 to 23 it ran through the dock to free a port for DATA. Writes behind the dock capped near 1.5 GB/s, and after a restart on the morning of November 23 this screen stayed dark, cause not found. It went back to R4 that day.',
            "Until November 16 it ran on the mini's HDMI port, which held it to 144 Hz with no VRR (the monitor's HDMI maximum). There macOS picked YCbCr Limited with a generic profile and it needed a manual fix in BetterDisplay. On DisplayPort it came up RGB Full with its own profile.",
            'A <a href="ktc-h24t7-hdmi.html">second H24T7</a> sits to its left, on DisplayPort from port R1. Both report the same identity to macOS, so tell them apart by port.',
            'Its HDMI input carries the <a href="../macbook-pro.html">MacBook</a>, at 144 Hz. One of the two KTCs is fed from the MacBook\'s own HDMI port, the other from its Ivanky dock. Both computers stay plugged in; the monitor\'s input button switches between them, no KVM.',
        ])),
    ]))

# ---------------------------------------------------------------- KTC #2 (HDMI)
D.append(dict(
    slug="ktc-h24t7-hdmi", name="KTC H24T7 #2", em="second display", group="Displays", bus="dp", spd="DisplayPort · 180 Hz",
    card="A second 24-inch 1440p KTC, at 180 Hz with VRR on DisplayPort from the mini's port R1.",
    lede="The second display, the same model as the main one. A 24-inch 1440p Fast IPS panel at 180 Hz with VRR, on the left of the desk. It runs DisplayPort end to end from the mini's port R1.",
    path=[MINI, ("wire", "R1 · USB-C to DP", "dp"), ("node", "USB-C to DP cable", "4 lanes · HBR3", None), ("wire", "DisplayPort", "dp"), ("node", "KTC H24T7", "1440p · 180 Hz · VRR", "me")],
    stats=[("180", "Hz", "refresh, with VRR"), ("2560×1440", "", "panel"), ("400", "nits", "HDR400"), ("~95", "%", "DCI-P3")],
    body=[
        sec("The panel", '<p>The same panel as the <a href="ktc-h24t7.html">main display</a>: 24-inch Fast IPS, 2560×1440, 400 nits, about 95% DCI-P3.</p>'),
        sec("How it is connected", spec([
            ("Port", "Mac mini Thunderbolt port R1"),
            ("Cable", "USB-C to DisplayPort"),
            ("Signal", "DisplayPort alt mode, 4 lanes at HBR3, no compression (no DSC)"),
            ("Running at", "Looks like 2560×1440 in HiDPI (5120×2880 backing) at 180 Hz, VRR 50 to 180 Hz"),
            ("Color", "RGB Full, 10-bit, with its own H24T7 color profile"),
            ("Role", "Second display"),
        ])),
        sec("Things to know", notes([
            "Keep it on DisplayPort. Through an HDMI 1.4-class USB-C to HDMI cable it dropped to 75 Hz.",
            'Its HDMI input carries the <a href="../macbook-pro.html">MacBook</a>, at 144 Hz. One of the two KTCs is fed from the MacBook\'s own HDMI port, the other from its Ivanky dock. That is plenty for work. Both computers stay plugged in; the monitor\'s input button switches between them, no KVM.',
            "All three of the mini's back Thunderbolt ports are in use: this display on R1, the main display on R4 and the dock on R2.",
        ])),
    ]))

# ---------------------------------------------------------------- Dell (spare)
D.append(dict(
    slug="dell-s2425hs", name="Dell S2425HS", em="spare display", group="Displays", bus="hdmi", spd="Not connected",
    card="24-inch 1080p IPS at 100 Hz. Unplugged from the mini on November 15, 2026, replaced by a second KTC.",
    lede="The former second display, now a spare. A 24-inch 1080p IPS panel, 100 Hz at most. A second KTC H24T7 took its place on the mini's HDMI port on November 15, 2026.",
    checked="November 15, 2026",
    path=[MINI, ("wire", "HDMI · until Nov 15", "hdmi"), ("node", "Dell S2425HS", "1080p · 100 Hz · spare", "me")],
    stats=[("100", "Hz", "refresh, panel max"), ("1920×1080", "", "panel"), ("250", "nits", ""), ("99", "%", "sRGB")],
    body=[
        sec("The panel", spec([
            ("Panel", "24-inch IPS, 1920×1080"),
            ("Refresh", "100 Hz, the panel's maximum"),
            ("Brightness", "250 nits"),
            ("Color", "8-bit, 99% sRGB"),
            ("Contrast", "1500:1"),
        ])),
        sec("Status", spec([
            ("Now", "Not connected to the Mac mini"),
            ("Until Nov 15", "Mac mini HDMI, looks like 1920×1080 in HiDPI (3840×2160 backing) at 100 Hz"),
            ("Replaced by", '<a href="ktc-h24t7.html">KTC H24T7</a>, now the main display'),
        ])),
        sec("Things to know", notes([
            'Next to a <a href="ktc-h24t7.html">KTC</a> its white never quite matched: this is an sRGB 250-nit panel and the KTC is a wide-gamut 400-nit one. Two identical KTCs solve that.',
        ])),
    ]))

# ---------------------------------------------------------------- LAN
D.append(dict(
    slug="lan-adapter", checked="November 20, 2026", name="Realtek 2.5G LAN", em="USB adapter", group="Other", bus="net", spd="5 Gb/s USB · idle",
    card="Realtek RTL8156 2.5 Gb Ethernet on the dock's USB hub. Present but not in use.",
    lede="A spare network port. A Realtek RTL8156 2.5 Gb Ethernet adapter on the dock's USB hub. Nothing is plugged into it.",
    path=[MINI, UPLINK, DOCK, ("wire", "USB hub · 5 Gb/s", "usb5"), ("node", "Realtek RTL8156", "en12 · not in use", "me")],
    stats=[("2.5", "Gb/s", "Ethernet, rated"), ("5", "Gb/s", "USB link"), ("en12", "", "interface")],
    body=[
        sec("The adapter", spec([
            ("Chip", 'Realtek RTL8156 <span class="mono">(0bda:8156)</span>'),
            ("macOS name", "USB 10/100/1G/2.5G LAN, interface en12"),
            ("Link", "USB 5 Gb/s, about 1.3 W"),
            ("Where", "The Wavlink's USB 3 hub, behind one of its Parade hubs"),
            ("Status", "No cable, no address. Not in use."),
        ])),
        sec("Why it is idle", '<p>The mini has its own 2.5 Gb Ethernet port (en0), and that carries all the traffic through the <a href="home-network.html">home network</a>: about 2.13 Gb/s down and 2.12 Gb/s up. A second 2.5 Gb port through a shared USB hub would add nothing, so this one stays empty.</p>'),
    ]))

# ---------------------------------------------------------------- Blu-ray
D.append(dict(
    slug="blu-ray", checked="November 30, 2026", name="Blu-ray burner", em="LG BU40N", group="Other", bus="usb2", spd="480 Mb/s USB 2",
    card="ASUS SBW-06D2X-U slim Blu-ray burner with an LG BU40N inside, on the dock's USB 2 side. Rips UHD discs.",
    lede="For discs. An ASUS SBW-06D2X-U slim Blu-ray burner with an LG BU40N drive inside, on the dock's USB 2 side. It replaced a Matshita UJ260 by November 30.",
    path=[MINI, UPLINK, DOCK, ("wire", "USB 2 · 480 Mb/s", "usb2"), ("node", "ASUS bridge", "0411:55aa", None), ("wire", "SATA", "usb2"), ("node", "LG BU40N", "BD / DVD burner", "me")],
    stats=[("480", "Mb/s", "USB 2 link"), ("6x", "", "Blu-ray read"), ("UHD", "", "rips, with LibreDrive")],
    body=[
        sec("The drive", spec([
            ("Drive", "ASUS SBW-06D2X-U, revision A102. Inside is an LG BU40N (MediaTek MT1959); macOS reports HL-DT-ST BD-RE BU40N."),
            ("Firmware", "1.03, patched so LibreDrive runs in MakeMKV and UHD discs rip. Skip LG and ASUS firmware updates: they can undo the patch."),
            ("USB bridge", 'Buffalo-made bridge <span class="mono">(0411:55aa)</span>. macOS lists it as "ASUS External Drive".'),
            ("Link", "USB 2, 480 Mb/s"),
            ("Where", "The Wavlink's USB 2 side, behind two Parade hubs"),
            ("Software", "MakeMKV for ripping. macOS calls the drive unsupported, which is normal for drives Apple did not make."),
        ])),
        sec("Is USB 2 enough?", '<p>Nearly. USB 2 gives about 25 to 30 MB/s in practice, and Blu-ray at 6x is about 27 MB/s, so the two are evenly matched.</p>'),
    ]))

# ---------------------------------------------------------------- Home network
D.append(dict(
    slug="home-network", checked="December 17, 2026", name="Home network", em="wired 2.5 Gb", group="Network", bus="net", spd="2.5 Gb/s Ethernet",
    card="The mini's built-in 2.5 Gb Ethernet into an ACASIS 2.5 Gb switch. 2.10 Gb/s down and 2.17 Gb/s up in the last test.",
    lede="How the mini reaches the internet. Its built-in 2.5 Gb Ethernet port runs to an ACASIS 2.5 Gb Ethernet switch, and from there to the router.",
    path=[MINI, ("wire", "en0 · 2500Base-T", "net"), ("node", "ACASIS 2.5GbE switch", "Ethernet hub for the desk", "me"), ("wire", "Ethernet", "net"), ("node", "Router", "internet", None)],
    stats=[("2.10", "Gb/s", "down"), ("2.17", "Gb/s", "up"), ("10.7", "ms", "idle latency"), ("0.70", "ms", "ping to the router")],
    body=[
        sec("The link", spec([
            ("Mac port", "Built-in 2.5 Gb Ethernet, interface en0"),
            ("Plugged into", "ACASIS 2.5 Gb Ethernet switch"),
            ("Negotiated", "2500Base-T, full duplex, flow control on. That is the port's top speed."),
            ("MTU", "1500"),
            ("Role", "Default route. All of the mini's traffic goes over this cable."),
            ("Router ping", "0.62 / 0.76 / 0.86 ms (min / average / max), 10 of 10 packets returned"),
        ]),
            '<p class="note-t">Read from ifconfig and ping on November 11, 2026.</p>'),
        sec("A detailed speed test", '<p class="note-t">Apple\'s <span class="mono">networkQuality</span> on en0, November 11, 2026 at 6:42 PM. The test ran for 21.6 seconds.</p>',
            table(["Measure", "Result", "Detail"], [
                ("Download", "2.128 Gb/s", "5.56 GB moved over 8 flows"),
                ("Upload", "2.124 Gb/s", "4.47 GB moved over 16 flows"),
                ("Idle latency", "10.8 ms", "5,566 round trips per minute"),
                ("Responsiveness under load", "High", "1,411 round trips per minute, 42.5 ms"),
                ("Protocol", "HTTP/2", "100% of flows"),
                ("Accuracy", "High", "For capacity, latency and responsiveness"),
            ]),
            '<p>Both directions land at about 85% of the 2.5 Gb/s link, so the cable, the switch and the internet line all keep up with each other. Latency stays low while the line is full, which is what the High responsiveness rating means.</p>'),
        sec("All tests", table(["Date", "Interface", "Down", "Up", "Idle latency"], [
            ("Dec 17, 2026", "en0 · wired", "2.10 Gb/s", "2.17 Gb/s", "10.7 ms"),
            ("Nov 20, 2026", "en0 · wired", "2.30 Gb/s", "2.31 Gb/s", "11.0 ms"),
            ("Nov 16, 2026", "en0 · wired", "2.15 Gb/s", "2.10 Gb/s", "9.4 ms"),
            ("Nov 15, 2026", "en0 · wired", "2.15 Gb/s", "2.09 Gb/s", "9.9 ms"),
            ("Nov 11, 2026", "en0 · wired", "2.13 Gb/s", "2.12 Gb/s", "10.8 ms"),
            ("Nov 7, 2026", "en0 · wired", "2.15 Gb/s", "2.12 Gb/s", "15 ms"),
            ("Oct 17, 2026", "en0 · wired", "2.29 Gb/s", "2.18 Gb/s", "—"),
            ("Dec 17, 2026", "en1 · Wi-Fi 7, 6 GHz", "670 Mb/s", "980 Mb/s", "15.0 ms"),
            ("Nov 20, 2026", "en1 · Wi-Fi 7, 6 GHz", "743 Mb/s", "937 Mb/s", "13.3 ms"),
            ("Nov 16, 2026", "en1 · Wi-Fi 7, 5 GHz", "254 Mb/s", "266 Mb/s", "14.7 ms"),
            ("Nov 15, 2026", "en1 · Wi-Fi 7, 5 GHz", "179 Mb/s", "270 Mb/s", "15.5 ms"),
            ("Nov 7, 2026", "en1 · Wi-Fi 7, 5 GHz", "226 Mb/s", "238 Mb/s", "17 ms"),
        ], num=(2, 3, 4)),
            '<p class="note-t">Wired has held at 2.1 to 2.3 Gb/s across seven tests. On 5 GHz Wi-Fi managed about a tenth of that: three runs on November 16 gave 220 to 258 Mb/s down and 252 to 289 Mb/s up. On 6 GHz (channel 37, 160 MHz) on November 20 it reached 743 down and 937 up, about a third of wired. Router ping on November 16: 0.68 ms average, no loss.</p>'),
        sec("Things to know", notes([
            "The mini also has Wi-Fi 7 (en1) connected, but the wired port is the default route.",
            'A second 2.5 Gb port sits unused on the dock: the <a href="lan-adapter.html">Realtek LAN adapter</a>.',
        ])),
    ]))

SLUGS = [d["slug"] for d in D]
for i, d in enumerate(D):
    prev, nxt = D[i - 1], D[(i + 1) % len(D)]
    hero = (f'<div class="eyebrow"><a href="../index.html">Home</a> / <a href="../mac-mini.html">Mac mini setup</a> / {d["group"]} / <b>{d["spd"]}</b></div>\n'
            f'<h1>{d["name"]} <em>{d["em"]}</em></h1>\n<p class="lede">{d["lede"]}</p>\n{path(d["path"])}\n{stats(d["stats"])}')
    pager = (f'<div class="pager"><a href="{prev["slug"]}.html">&larr; {prev["name"]}</a>'
             f'<a href="../mac-mini.html">All devices</a><a href="{nxt["slug"]}.html">{nxt["name"]} &rarr;</a></div>')
    foot = f'<p class="note-t">Read from system_profiler, smartctl and fio on the Mac mini. Checked {d.get("checked", CHECKED)}.</p>'
    page(f'devices/{d["slug"]}.html', f'{d["name"]} · Mac mini setup', d["card"], d["bus"], hero, "\n".join(d["body"]) + "\n" + foot + "\n" + pager)

# ================================================================= hub
svg = (ROOT / "_src/diagram.svg").read_text().replace('<text x="28" y="650" class="tm">192.168.1.2</text>', "")
HITS = [("ktc-h24t7", "dp", 190, 30, 165, 118), ("ktc-h24t7-hdmi", "dp", 15, 30, 165, 118), ("ssd-backup", "usb", 15, 780, 165, 106), ("mirror-drive", "usb5", 760, 630, 385, 62),
        ("wavlink-dock", "tb", 430, 40, 230, 100), ("media", "tb", 760, 150, 385, 62), ("data", "tb", 760, 226, 385, 62),
        ("scratch-disk", "usb", 190, 780, 165, 106), ("lan-adapter", "net", 760, 478, 385, 62),
        ("blu-ray", "usb2", 760, 554, 385, 62), ("home-network", "net", 15, 560, 165, 110)]
names = {d["slug"]: d["name"] for d in D}
hits = "".join(f'<a href="devices/{s}.html" class="b-{b}" aria-label="{names[s]}"><rect class="hit" x="{x}" y="{y}" width="{w}" height="{h}" rx="8"/></a>' for s, b, x, y, w, h in HITS)
svg = svg.replace("</svg>", hits + "</svg>")
KEYS = [("tb", "Thunderbolt / USB4 40 Gb/s"), ("dp", "DisplayPort"), ("usb", "USB 10 Gb/s"), ("usb5", "USB 5 Gb/s"), ("usb2", "USB 2"), ("net", "Ethernet")]
fig = ('<figure class="wiring"><div class="dscroll">' + svg + '</div><figcaption>'
       + "".join(f'<span class="key b-{b}"><i></i>{t}</span>' for b, t in KEYS)
       + '<span>R1, R2 and R4 are the numbers macOS gives the mini\'s Thunderbolt ports. Select a device to open its page.</span></figcaption></figure>')

cards = ""
for g in ["Dock", "Storage", "Displays", "Network", "Other"]:
    cards += f'<div class="grp">{g}</div><div class="grid">' + "".join(
        f'<a class="card b-{d["bus"]}" href="devices/{d["slug"]}.html"><span class="spd">{d["spd"]}</span><b>{d["name"]}</b><span>{d["card"]}</span><span class="go">Details &rarr;</span></a>'
        for d in D if d["group"] == g) + "</div>\n"

L = lambda s, t: f'<a href="devices/{s}.html">{t}</a>'
OK = '<span class="okk">✓ max</span>'
hub = "\n".join([
    f'<section><h2>What is plugged into what</h2>{fig}</section>',
    f'<section><h2>The devices</h2><p class="note-t">Each one has its own page: what it is, the chip inside, the path its signal takes from the mini, and what it measured.</p>{cards}</section>',
    sec("The machine", spec([
        ("Model", "Mac mini (Mac18,5), 2026"),
        ("Chip", "Apple M6: 12-core CPU (2 Super, 4 Performance, 6 Efficiency), 12-core GPU"),
        ("Memory and storage", "16 GB, 512 GB internal SSD (236 GB used)"),
        ("Software", "macOS 27.2.1"),
        ("Back ports", "3 Thunderbolt 4 (R1 second monitor, R4 main monitor, R2 dock), HDMI (free), 2.5 Gb Ethernet"),
        ("Front ports", "2 USB-C at 10 Gb/s (a UGREEN USB hub with SSD BACKUP and the Scratch Disk; the other kept free for a random device), headphone jack"),
        ("Wireless", "Wi-Fi 7, Bluetooth 6. MX Keys S keyboard and MX Anywhere 3S mouse over Bluetooth."),
    ])),
    sec("Every link, against its maximum", '<p class="note-t">Port maximum against what macOS reports as negotiated, read December 20, USB drives December 22. Everything on the dock shares its one 40 Gb/s link to the mini, and its USB devices also share one 10 Gb/s hub inside it. The monitors, SSD BACKUP and the Scratch Disk don\'t touch the dock: the two drives share a UGREEN hub on one front USB-C port, and the other is kept free.</p>',
        table(["Connection", "Chip", "Port maximum", "Negotiated", ""], [
            ("Mac mini → " + L("wavlink-dock", "Wavlink dock") + '<br><span class="sub">Thunderbolt port R2</span>', "Wavlink TB5 controller", "40 Gb/s (TB4 host)", "40 Gb/s, USB4 v2 mode", OK),
            ("Mac mini → " + L("ktc-h24t7-hdmi", "KTC H24T7 #2") + '<br><span class="sub">Left. Port R1, USB-C to DP cable</span>', "DP alt mode", "DP 4 lanes, HBR3", "4 lanes, top rate, no compression · 180 Hz, VRR", OK),
            ("Mac mini → " + L("ktc-h24t7", "KTC H24T7") + '<br><span class="sub">Main, right. Port R4, USB-C to DP cable</span>', "DP alt mode", "DP 4 lanes, HBR3", "4 lanes, top rate, no compression · 180 Hz, VRR", OK),
            ("Mac mini → UGREEN USB hub" + '<br><span class="sub">Front USB-C, since December 20. Its HDMI port does nothing here: no video on the front ports</span>', "Genesys 05e3:0625", "10 Gb/s", "10 Gb/s", OK),
            ("↳ " + L("ssd-backup", "SSD BACKUP") + '<br><span class="sub">Fanxiang enclosure</span>', "Realtek RTL9210", "10 Gb/s", "10 Gb/s", OK),
            ("↳ " + L("scratch-disk", "Scratch Disk") + '<br><span class="sub">UGREEN enclosure</span>', "Realtek RTL9210", "10 Gb/s", "10 Gb/s", OK),
            ("Wavlink → Media's ACASIS enclosure", "ACASIS TBU405Pro", "40 Gb/s", "40 Gb/s", OK),
            ("↳ " + L("media", "Media") + " · Crucial P310", "Crucial P310 (QLC)", "PCIe Gen3 x4 (enclosure)", "Gen3 x4, 8 GT/s", OK),
            ("Wavlink → DATA\'s Mokin enclosure", "ASMedia 246x", "40 Gb/s", "40 Gb/s USB4", OK),
            ("↳ " + L("data", "DATA") + " · Samsung 990 PRO" + '<br><span class="sub">FileVault-encrypted</span>', "Samsung 990 PRO", "PCIe Gen4 x4", "Gen4 x4, 16 GT/s", OK),
            ("Wavlink → " + L("mirror-drive", "Mirror drive") + " · Seagate Expansion Desk 8 TB" + '<br><span class="sub">USB-A port, own power supply</span>', "Seagate 0bc2:20aa", "5 Gb/s (drive)", "5 Gb/s", OK),
            ("Wavlink → " + L("lan-adapter", "2.5G LAN adapter"), "Realtek RTL8156", "5 Gb/s", "5 Gb/s", OK),
            ("Wavlink → " + L("blu-ray", "Blu-ray burner") + " · LG BU40N", "ASUS External Drive bridge", "USB 2", "480 Mb/s", OK),
            ("Mac mini → " + L("home-network", "home network") + '<br><span class="sub">en0, into the ACASIS 2.5GbE switch</span>', "Built-in 2.5GbE", "2.5 Gb/s", "2500Base-T full duplex", OK),
        ])),
    sec("Drive speeds", '<p class="note-t">fio, 8 GB direct I/O, latest run per drive, median of three. No errors in any run.</p>',
        bars([
            ("Internal SSD", "alone, Nov 28", 6344, 6547, "usb2"),
            ("DATA · 990 PRO", "alone, encrypted, Dec 11", 3652, 3830, "tb"),
            ("Media · P310", "alone, ACASIS, Dec 12", 2534, 3162, "tb"),
            ("DATA + Media", "together, Nov 23", 4021, 4019, "tb"),
            ("SSD BACKUP · SN350", "read-only, behind the hub, Dec 20", None, 778, "usb"),
            ("Scratch Disk · KingSpec", "alone, behind the hub, Dec 20", 1004, 917, "usb"),
            ("Mirror drive · Expansion Desk", "new file written; mirrored files read, Dec 22", 68, 174, "usb5"),
        ]),
        '<p class="note-t">Each NVMe drive alone gets its full speed; together DATA and Media split the dock\'s ceiling, about 4.0 GB/s each way. That combined test ran before Media moved to its slower ACASIS enclosure on December 12.</p>'),
    sec("Storage", table(["Volume", "Drive", "Used", "Size", "Temp"], [
        ("Macintosh HD", "Apple 512 GB internal", "236 GB", "494 GB", "35 °C"),
        (L("media", "Media"), "Crucial P310 2 TB, ACASIS enclosure (fan)", "1.21 TB", "2.0 TB", "30 °C"),
        (L("data", "DATA"), "Samsung 990 PRO 1 TB, Mokin enclosure, encrypted", "188 GB", "1.0 TB", "39 °C"),
        (L("ssd-backup", "SSD BACKUP"), "WD Green SN350 2 TB, Fanxiang enclosure on the front-port hub, Time Machine (internal drive only)", "114 GB", "2.0 TB", "44 °C"),
        (L("scratch-disk", "Scratch Disk"), "KingSpec 512 GB NVMe, UGREEN enclosure on the front-port hub", "15 GB", "512 GB", "—"),
        (L("mirror-drive", "Mirror drive"), "Seagate Expansion Desk 8 TB hard drive, own power supply, on the dock, three mirror volumes", "1.64 TB", "8.0 TB", "—"),
    ], num=(2, 3, 4)), '<p class="note-t">Used space December 18 (mirror drive December 22), temperatures idle. The three NVMe drives inside the Mac and behind the dock show 0% wear and no media errors. USB enclosures don\'t pass SMART through; SSD BACKUP\'s Fanxiang shows temperature and health on its own screen.</p>'),
    sec("Network", table(["Interface", "Link", "Down", "Up", "Idle ping"], [
        ("en0 · wired", "2.5GbE via the ACASIS switch, default route", "2.10 Gb/s", "2.17 Gb/s", "10.7 ms"),
        ("en1 · Wi-Fi 7", "6 GHz, 160 MHz, 2161 Mb/s link", "670 Mb/s", "980 Mb/s", "15.0 ms"),
    ], num=(2, 3, 4)), '<p class="note-t">Both measured December 17. Wired carries the traffic; Wi-Fi gets roughly a third to half of it, with jittery latency. Details on the ' + L("home-network", "home network page") + '.</p>'),
    '<section><h2>Worth remembering</h2><div class="callouts">'
    '<div class="callout attn"><h3>Eject before unplugging</h3><p>Unsafe shutdowns on record: P310 59, 990 PRO 72, internal 12. No data errors on any drive.</p></div>'
    '<div class="callout attn"><h3>Video is king: a dock does video or fast drives</h3><p>Video through the dock reserves Thunderbolt bandwidth and caps writes behind it near 1.5 GB/s. So the dock carries the SSDs and both monitors plug into the mini. The <a href="macbook-pro.html">MacBook</a> makes the opposite choice.</p></div>'
    '<div class="callout"><h3>Two enclosures need the dock</h3><p>The mini runs only one bus-powered NVMe enclosure reliably. The Wavlink\'s own power supply lets both run at 40 Gb/s.</p></div>'
    '<div class="callout"><h3>One front USB-C kept free</h3><p>The mini\'s second front USB-C (10 Gb/s) stays open for whatever needs plugging in. SSD BACKUP and the Scratch Disk share a small UGREEN hub on the first, which costs the Scratch Disk only 2 to 6%. Just those two: with the mirror drive on it as well, the Scratch Disk kept resetting on writes.</p></div>'
    '</div></section>',
    sec("Next to the MacBook Pro", table(["", "This Mac mini", "Mac Work Book Pro"], [
        ("Chip", "Apple M6", "Apple M5 Pro"),
        ("CPU", "12 cores: 2 Super, 4 Performance, 6 Efficiency", "18 cores: 6 Super, 12 Performance"),
        ("GPU", "12 cores", "20 cores"),
        ("Memory", "16 GB", "48 GB"),
        ("Internal SSD", "512 GB", "1 TB"),
        ("Thunderbolt", "Thunderbolt 4, 40 Gb/s", "Thunderbolt 5, up to 120 Gb/s"),
    ]), '<p class="note-t">The MacBook Pro is no longer cabled to the mini. It runs from its own dock. See the <a href="macbook-pro.html">MacBook Pro page</a>.</p>'),
    sec("Desk layout PDFs", '<p class="note-t">Printable layouts of both desks: the mini on December 22, the MacBook on November 27.</p>', '<div class="grid"><a class="card" href="downloads/mac-mini-desk-layout-2026-12-22.pdf"><span class="spd">PDF · Dec 22, 2026</span><b>Mac mini desk layout</b><span>Port diagram, negotiated links, storage and drive speeds.</span><span class="go">Open PDF &rarr;</span></a><a class="card" href="downloads/macbook-pro-desk-layout-2026-11-27.pdf"><span class="spd">PDF · Nov 27, 2026</span><b>MacBook Pro desk layout</b><span>The MacBook on the Ivanky 13-in-1 USB-C dock, its backups and network.</span><span class="go">Open PDF &rarr;</span></a></div>'),
])
hero = ('<div class="eyebrow"><a href="index.html">Home</a> / Layout December 22, 2026 · Mac18,5</div>\n'
        '<h1>Mac mini <em>desk setup</em></h1>\n'
        '<p class="lede">My play toy: an Apple M6 Mac mini, what is plugged into it, the chip inside each device, and the speed every link actually runs at.</p>\n'
        + stats([("40", "Gb/s", "dock uplink"), ("~4.0", "GB/s", "drives behind the dock, combined"), ("6", "drives", "14 TB in all"), ("180 + 180", "Hz", "two displays"), ("0", "data errors", "in any drive test")]))
page("mac-mini.html", "Mac mini setup",
     "An Apple M6 Mac mini with a Thunderbolt 5 dock, six drives and two monitors: what is plugged into what, a page for each device, and measured speeds.",
     "tb", hero, hub, one=False)
