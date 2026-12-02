import csv
from datetime import datetime
import flet as ft

NAVY = "#0F172A"
EMERALD = "#065F46"
MINT_BG = "#DCFCE7"
MINT_TEXT = "#166534"
AMBER_BG = "#FEF3C7"
AMBER_TEXT = "#92400E"
RED_BG = "#FEE2E2"
RED_TEXT = "#B91C1C"
GRAY_BG = "#F1F5F9"
CANVAS = "#F8FAFC"
WHITE = "#FFFFFF"
BORDER = "#E2E8F0"
TEXT_MUTED = "#475569"


def box_border(color: str, width: float = 1):
    side = ft.BorderSide(width, color)
    return ft.Border(top=side, bottom=side, left=side, right=side)


def status_pill(status: str):
    if status in ["Paid", "Active", "Approved", "Smart Gate", "Open"]:
        bg, fg = MINT_BG, MINT_TEXT
    elif status in ["Pending", "Partial"]:
        bg, fg = AMBER_BG, AMBER_TEXT
    elif status in ["Unpaid", "Inactive", "Rejected"]:
        bg, fg = RED_BG, RED_TEXT
    else:
        bg, fg = GRAY_BG, TEXT_MUTED

    return ft.Container(
        bgcolor=bg,
        padding=ft.Padding(10, 4, 10, 4),
        border_radius=20,
        content=ft.Text(status, size=11, weight=ft.FontWeight.BOLD, color=fg),
    )


def render_admin_app(page: ft.Page, admin_name: str, flat_no: str, society: str, on_logout):
    page.clean()
    page.bgcolor = CANVAS
    page.scroll = None

    state = {
        "tab": "Overview",
        "ops_subtab": "Bookings",
        "member_filter": "All",
        "member_search": "",
        "rules": {
            "bank": "HDFC Bank",
            "account": "50200087293401",
            "upi": "florencia.chs@hdfcbank",
            "monthly_fee": 4500,
            "penalty_per_day": 25,
        },
        "pending_upi": [
            {
                "id": 101,
                "flat": "B-301",
                "member": "Vikramaditya Joshi",
                "month": "Nov 2026 Maintenance",
                "amount": 6500,
                "utr": "432981047291",
                "date": "01 Dec 2026",
            }
        ],
        "invoices": [
            {"id": 1, "flat": "A-101", "member": "Rajeshwar Deshmukh", "month": "Nov 2026", "amount": 4625, "status": "Unpaid", "mode": "—"},
            {"id": 2, "flat": "A-102", "member": "Aarav Kulkarni", "month": "Nov 2026", "amount": 6500, "status": "Unpaid", "mode": "—"},
            {"id": 3, "flat": "B-204", "member": "Vikramaditya Joshi", "month": "Nov 2026", "amount": 4500, "status": "Paid", "mode": "UPI"},
            {"id": 4, "flat": "B-301", "member": "Neha Patwardhan", "month": "Nov 2026", "amount": 6500, "status": "Pending", "mode": "UTR-432981047291"},
            {"id": 5, "flat": "C-301", "member": "Santosh Kumar", "month": "Nov 2026", "amount": 5250, "status": "Paid", "mode": "NEFT"},
            {"id": 6, "flat": "C-302", "member": "Priya Nair", "month": "Nov 2026", "amount": 5250, "status": "Paid", "mode": "UPI"},
        ],
        "members": [
            {"flat": "A-101", "name": "Rajeshwar Deshmukh", "role": "Committee Admin", "type": "Owner", "mobile": "9823011001", "active": True},
            {"flat": "A-102", "name": "Aarav Kulkarni", "role": "Resident", "type": "Owner", "mobile": "9823011002", "active": True},
            {"flat": "B-204", "name": "Vikramaditya Joshi", "role": "Resident", "type": "Owner", "mobile": "9823011004", "active": True},
            {"flat": "B-301", "name": "Neha Patwardhan", "role": "Resident", "type": "Tenant", "mobile": "9823011005", "active": True},
            {"flat": "C-301", "name": "Santosh Kumar", "role": "Resident", "type": "Owner", "mobile": "9823011006", "active": True},
            {"flat": "C-302", "name": "Priya Nair", "role": "Resident", "type": "Owner", "mobile": "9823011007", "active": True},
        ],
        "bookings": [
            {
                "id": 1,
                "amenity": "Terrace Party Lawn",
                "flat": "B-204",
                "member": "Vikramaditya Joshi",
                "date": "12 Dec 2026",
                "guests": "60 guests",
                "fee": "₹5,000",
                "purpose": "Daughter 5th Birthday Celebration",
                "status": "Pending",
                "remark": "",
            },
            {
                "id": 2,
                "amenity": "Clubhouse Banquet Hall",
                "flat": "A-102",
                "member": "Aarav Kulkarni",
                "date": "06 Dec 2026",
                "guests": "45 guests",
                "fee": "₹3,500",
                "purpose": "10th Anniversary Dinner",
                "status": "Approved",
                "remark": "Approved. Music stops by 9:45 PM.",
            },
        ],
        "expenses": [
            {"title": "Security Services Agency", "cat": "Security", "date": "30 Nov 2026", "amount": 96000},
            {"title": "MSEDCL Common Electricity", "cat": "Utilities", "date": "28 Nov 2026", "amount": 42350},
            {"title": "KONE Elevator Annual AMC", "cat": "Maintenance", "date": "20 Nov 2026", "amount": 28500},
            {"title": "Garden & Housekeeping Staff", "cat": "Housekeeping", "date": "15 Nov 2026", "amount": 34800},
            {"title": "Water Tank & Sump Plumbing", "cat": "Repairs", "date": "10 Nov 2026", "amount": 17700},
        ],
        "polls": [
            {"title": "AGM Resolution 04: Rooftop 40 kW Solar Net-Metering Plant", "status": "Open", "votes": "2 Votes Cast"},
            {"title": "AGM Resolution 05: Basement EV Charger Sub-Meter Policy", "status": "Open", "votes": "4 Votes Cast"},
        ],
        "notices": [
            {"tag": "AGM • 18 NOV 2026", "text": "Annual General Meeting — Sun, 29 Nov at 10:30 AM in Clubhouse."},
            {"tag": "WATER • 22 NOV 2026", "text": "Overhead Tank Cleaning — Water supply paused Thu 10 AM–2 PM."},
        ],
        "guards": [
            {"name": "Mahesh Bhosale", "gate": "Main Gate 1", "pin": "1122", "active": True},
            {"name": "Rajiv Yadav", "gate": "Service Gate 2", "pin": "3344", "active": True},
        ],
    }

    def toast(msg: str, is_error: bool = False):
        sb = ft.SnackBar(
            content=ft.Text(msg, color=WHITE, weight=ft.FontWeight.W_500),
            bgcolor="#B91C1C" if is_error else EMERALD,
        )
        page.overlay.append(sb)
        sb.open = True
        page.update()

    def open_dialog(dlg: ft.AlertDialog):
        page.overlay.append(dlg)
        dlg.open = True
        page.update()

    def close_dialog(dlg: ft.AlertDialog):
        dlg.open = False
        page.update()

    def calc_collections():
        return sum(i["amount"] for i in state["invoices"] if i["status"] == "Paid")

    def calc_pending_dues():
        return sum(i["amount"] for i in state["invoices"] if i["status"] in ["Unpaid", "Pending"])

    def active_flats_count():
        return sum(1 for m in state["members"] if m["active"])

    # ==========================================
    # LIVE ACTIONS (APPROVALS, MODALS, EXPORTS)
    # ==========================================
    def handle_upi_decision(upi_item: dict, approve: bool):
        state["pending_upi"] = [u for u in state["pending_upi"] if u["id"] != upi_item["id"]]
        for inv in state["invoices"]:
            if inv["flat"] == upi_item["flat"] and inv["status"] in ["Pending", "Unpaid"]:
                inv["status"] = "Paid" if approve else "Unpaid"
                inv["mode"] = f"UPI-{upi_item['utr']}" if approve else "Rejected"
                break
        if approve:
            toast(f"Approved ₹{upi_item['amount']:,} for Flat {upi_item['flat']}!")
        else:
            toast(f"Rejected receipt for Flat {upi_item['flat']}.", is_error=True)
        refresh()

    def open_generate_invoices_dialog(e):
        tf_month = ft.TextField(value="Dec 2026", label="Billing Month", border_radius=10, text_size=13)
        tf_amt = ft.TextField(
            value=str(state["rules"]["monthly_fee"]),
            label="Base Maintenance (₹)",
            keyboard_type=ft.KeyboardType.NUMBER,
            border_radius=10,
            text_size=13,
        )

        def generate_now(ev):
            month = (tf_month.value or "Dec 2026").strip()
            try:
                amt = int(tf_amt.value or state["rules"]["monthly_fee"])
            except ValueError:
                amt = state["rules"]["monthly_fee"]

            count = 0
            for m in state["members"]:
                if m["active"]:
                    state["invoices"].insert(
                        0,
                        {
                            "id": len(state["invoices"]) + 100 + count,
                            "flat": m["flat"],
                            "member": m["name"],
                            "month": month,
                            "amount": amt,
                            "status": "Unpaid",
                            "mode": "—",
                        },
                    )
                    count += 1
            close_dialog(dlg)
            toast(f"Generated {count} invoices for {month} (₹{amt:,} each)!")
            refresh()

        dlg = ft.AlertDialog(
            title=ft.Text("Bulk Generate Invoices", weight=ft.FontWeight.BOLD, color=NAVY),
            content=ft.Column(tight=True, spacing=10, controls=[tf_month, tf_amt]),
            actions=[
                ft.TextButton("Cancel", on_click=lambda ev: close_dialog(dlg)),
                ft.ElevatedButton("Generate All", bgcolor=NAVY, color=WHITE, on_click=generate_now),
            ],
        )
        open_dialog(dlg)

    def open_offline_payment_dialog(e):
        unpaid = [i for i in state["invoices"] if i["status"] != "Paid"]
        if not unpaid:
            toast("All invoices are already Paid!")
            return

        opts = [ft.dropdown.Option(f"{i['id']}|{i['flat']} • {i['month']} (₹{i['amount']:,})") for i in unpaid]
        dd_inv = ft.Dropdown(value=opts[0].key, options=opts, border_radius=10, text_size=12)
        dd_mode = ft.Dropdown(
            value="Cash",
            options=[ft.dropdown.Option("Cash"), ft.dropdown.Option("Cheque"), ft.dropdown.Option("NEFT/IMPS")],
            border_radius=10,
            text_size=13,
        )
        tf_ref = ft.TextField(hint_text="Receipt / Cheque No.", border_radius=10, text_size=13)

        def save_offline(ev):
            inv_id = int((dd_inv.value or "0").split("|")[0])
            for inv in state["invoices"]:
                if inv["id"] == inv_id:
                    inv["status"] = "Paid"
                    inv["mode"] = f"{dd_mode.value} ({tf_ref.value or 'REC-01'})"
                    toast(f"Recorded {dd_mode.value} payment for Flat {inv['flat']}!")
                    break
            close_dialog(dlg)
            refresh()

        dlg = ft.AlertDialog(
            title=ft.Text("Record Offline Payment", weight=ft.FontWeight.BOLD, color=NAVY),
            content=ft.Column(tight=True, spacing=10, controls=[dd_inv, dd_mode, tf_ref]),
            actions=[
                ft.TextButton("Cancel", on_click=lambda ev: close_dialog(dlg)),
                ft.ElevatedButton("Mark Paid", bgcolor=EMERALD, color=WHITE, on_click=save_offline),
            ],
        )
        open_dialog(dlg)

    def open_add_member_dialog(e):
        tf_flat = ft.TextField(hint_text="e.g. D-401", label="Flat Number", border_radius=10, text_size=13)
        tf_name = ft.TextField(hint_text="Full Name", label="Member Name", border_radius=10, text_size=13)
        tf_mob = ft.TextField(hint_text="10-digit mobile", label="Mobile Number", keyboard_type=ft.KeyboardType.PHONE, border_radius=10, text_size=13)
        dd_type = ft.Dropdown(value="Owner", options=[ft.dropdown.Option("Owner"), ft.dropdown.Option("Tenant")], border_radius=10, text_size=13)

        def save_member(ev):
            f_no = (tf_flat.value or "").strip().upper()
            m_name = (tf_name.value or "").strip()
            if not f_no or not m_name:
                toast("Flat Number ane Name nakho!", is_error=True)
                return
            state["members"].append(
                {
                    "flat": f_no,
                    "name": m_name,
                    "role": "Resident",
                    "type": dd_type.value or "Owner",
                    "mobile": (tf_mob.value or "9823011099").strip(),
                    "active": True,
                }
            )
            close_dialog(dlg)
            toast(f"Added {m_name} (Flat {f_no})!")
            refresh()

        dlg = ft.AlertDialog(
            title=ft.Text("Add Member / Flat", weight=ft.FontWeight.BOLD, color=NAVY),
            content=ft.Column(tight=True, spacing=10, controls=[tf_flat, tf_name, tf_mob, dd_type]),
            actions=[
                ft.TextButton("Cancel", on_click=lambda ev: close_dialog(dlg)),
                ft.ElevatedButton("Save Member", bgcolor=NAVY, color=WHITE, on_click=save_member),
            ],
        )
        open_dialog(dlg)

    def open_edit_rules_dialog(e):
        tf_upi = ft.TextField(value=state["rules"]["upi"], label="Society UPI ID", border_radius=10, text_size=13)
        tf_fee = ft.TextField(value=str(state["rules"]["monthly_fee"]), label="Monthly Maintenance (₹)", keyboard_type=ft.KeyboardType.NUMBER, border_radius=10, text_size=13)
        tf_pen = ft.TextField(value=str(state["rules"]["penalty_per_day"]), label="Late Penalty / Day (₹)", keyboard_type=ft.KeyboardType.NUMBER, border_radius=10, text_size=13)

        def save_rules(ev):
            state["rules"]["upi"] = (tf_upi.value or state["rules"]["upi"]).strip()
            try:
                state["rules"]["monthly_fee"] = int(tf_fee.value)
                state["rules"]["penalty_per_day"] = int(tf_pen.value)
            except ValueError:
                pass
            close_dialog(dlg)
            toast("Bank & Billing Rules updated!")
            refresh()

        dlg = ft.AlertDialog(
            title=ft.Text("Edit Bank & Billing Rules", weight=ft.FontWeight.BOLD, color=NAVY),
            content=ft.Column(tight=True, spacing=10, controls=[tf_upi, tf_fee, tf_pen]),
            actions=[
                ft.TextButton("Cancel", on_click=lambda ev: close_dialog(dlg)),
                ft.ElevatedButton("Save Rules", bgcolor=EMERALD, color=WHITE, on_click=save_rules),
            ],
        )
        open_dialog(dlg)

    def open_add_guard_dialog(e):
        tf_gname = ft.TextField(hint_text="e.g. Suresh Patil", label="Guard Name", border_radius=10, text_size=13)
        tf_gate = ft.TextField(value="North Wing Gate", label="Assigned Gate", border_radius=10, text_size=13)
        tf_pin = ft.TextField(hint_text="4-digit PIN (e.g. 5566)", label="4-Digit Login PIN", max_length=4, keyboard_type=ft.KeyboardType.NUMBER, border_radius=10, text_size=13)

        def save_guard(ev):
            gname = (tf_gname.value or "").strip()
            gpin = (tf_pin.value or "").strip()
            if not gname or len(gpin) != 4:
                toast("Guard Name ane 4-digit PIN nakho!", is_error=True)
                return
            state["guards"].append({"name": gname, "gate": tf_gate.value or "Main Gate", "pin": gpin, "active": True})
            close_dialog(dlg)
            toast(f"Guard {gname} added with PIN {gpin}!")
            refresh()

        dlg = ft.AlertDialog(
            title=ft.Text("Add Security Guard", weight=ft.FontWeight.BOLD, color=NAVY),
            content=ft.Column(tight=True, spacing=10, controls=[tf_gname, tf_gate, tf_pin]),
            actions=[
                ft.TextButton("Cancel", on_click=lambda ev: close_dialog(dlg)),
                ft.ElevatedButton("Create Guard PIN", bgcolor=NAVY, color=WHITE, on_click=save_guard),
            ],
        )
        open_dialog(dlg)

    def show_ca_audit_summary(e):
        coll = calc_collections()
        pend = calc_pending_dues()
        exp = sum(x["amount"] for x in state["expenses"])
        summary_text = (
            f"Society: {society}\n"
            f"Financial Year: FY 2026-27\n"
            f"Active Flats: {active_flats_count()} Flats\n"
            f"Total Maintenance Collected: ₹{coll:,}\n"
            f"Pending Maintenance Dues: ₹{pend:,}\n"
            f"Total Audited Expenses: ₹{exp:,}\n"
            f"Pending UPI Verifications: {len(state['pending_upi'])}"
        )
        dlg = ft.AlertDialog(
            title=ft.Text("1-Click CA Audit Summary", weight=ft.FontWeight.BOLD, color=NAVY),
            content=ft.Text(summary_text, size=13, color=NAVY),
            actions=[
                ft.TextButton("Close", on_click=lambda ev: close_dialog(dlg)),
                ft.ElevatedButton(
                    "Copy Summary",
                    bgcolor=EMERALD,
                    color=WHITE,
                    on_click=lambda ev: (page.set_clipboard(summary_text), close_dialog(dlg), toast("CA Audit Summary copied!")),
                ),
            ],
        )
        open_dialog(dlg)

    def export_csv_ledgers(e):
        filename = "PARISAR_CA_Audit_Ledgers.csv"
        with open(filename, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(["Flat", "Member", "Month", "Amount (INR)", "Status", "Payment Mode"])
            for inv in state["invoices"]:
                writer.writerow([inv["flat"], inv["member"], inv["month"], inv["amount"], inv["status"], inv["mode"]])
        toast(f"Exported {len(state['invoices'])} ledgers to {filename}!")

    # ==========================================
    # TAB 1: OVERVIEW (CONTROL DESK)
    # ==========================================
    def build_overview_tab():
        coll = calc_collections()
        pend = calc_pending_dues()
        flats = active_flats_count()
        upi_cnt = len(state["pending_upi"])

        def kpi_card(label: str, val: str, val_color: str = NAVY):
            return ft.Container(
                expand=True,
                bgcolor=WHITE,
                padding=14,
                border_radius=14,
                border=box_border(BORDER, 1),
                content=ft.Column(
                    spacing=4,
                    controls=[
                        ft.Text(label, size=12, color=TEXT_MUTED),
                        ft.Text(val, size=20, weight=ft.FontWeight.BOLD, color=val_color),
                    ],
                ),
            )

        kpi_grid = ft.Column(
            spacing=10,
            controls=[
                ft.Row(spacing=10, controls=[kpi_card("Collections (Nov)", f"₹{coll:,}"), kpi_card("Pending Dues", f"₹{pend:,}")]),
                ft.Row(
                    spacing=10,
                    controls=[
                        kpi_card("Active Flats", f"{flats} Flats"),
                        kpi_card("UPI Approvals", f"{upi_cnt} Pending", EMERALD if upi_cnt > 0 else TEXT_MUTED),
                    ],
                ),
            ],
        )

        if state["pending_upi"]:
            u = state["pending_upi"][0]
            upi_alert_card = ft.Container(
                bgcolor=WHITE,
                padding=16,
                border_radius=14,
                border=box_border(BORDER, 1),
                content=ft.Column(
                    spacing=8,
                    controls=[
                        ft.Text(f"UPI Payment Awaiting Approval ({upi_cnt})", size=15, weight=ft.FontWeight.BOLD, color=NAVY),
                        ft.Text(f"Flat {u['flat']} • ₹{u['amount']:,}", size=16, weight=ft.FontWeight.BOLD, color=EMERALD),
                        ft.Text(f"{u['member']} • UTR: {u['utr']}", size=12, color=TEXT_MUTED),
                        ft.Row(
                            spacing=10,
                            controls=[
                                ft.ElevatedButton(
                                    content=ft.Text("Approve", size=13, weight=ft.FontWeight.BOLD, color=WHITE),
                                    bgcolor=EMERALD,
                                    expand=True,
                                    height=42,
                                    style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=10)),
                                    on_click=lambda e, item=u: handle_upi_decision(item, True),
                                ),
                                ft.OutlinedButton(
                                    content=ft.Text("Reject", size=13, weight=ft.FontWeight.BOLD, color=NAVY),
                                    expand=True,
                                    height=42,
                                    style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=10)),
                                    on_click=lambda e, item=u: handle_upi_decision(item, False),
                                ),
                            ],
                        ),
                    ],
                ),
            )
        else:
            upi_alert_card = ft.Container(
                bgcolor=WHITE,
                padding=16,
                border_radius=14,
                border=box_border(BORDER, 1),
                content=ft.Row(
                    spacing=8,
                    controls=[
                        ft.Icon(name="check_circle", color=EMERALD, size=20),
                        ft.Text("All UPI payment receipts are verified!", size=13, weight=ft.FontWeight.W_600, color=NAVY),
                    ],
                ),
            )

        shortcuts_card = ft.Container(
            bgcolor=WHITE,
            padding=16,
            border_radius=14,
            border=box_border(BORDER, 1),
            content=ft.Column(
                spacing=10,
                controls=[
                    ft.Text("Quick Committee Shortcuts", size=15, weight=ft.FontWeight.BOLD, color=NAVY),
                    ft.Row(
                        spacing=8,
                        controls=[
                            ft.OutlinedButton("CA Audit CSV", expand=True, on_click=export_csv_ledgers),
                            ft.OutlinedButton("Bank Rules", expand=True, on_click=lambda e: (state.update({"tab": "More"}), refresh())),
                            ft.OutlinedButton("AGM Polls", expand=True, on_click=lambda e: (state.update({"tab": "Operations", "ops_subtab": "Polls"}), refresh())),
                        ],
                    ),
                ],
            ),
        )

        return ft.Column(
            spacing=14,
            controls=[
                ft.Text(f"Committee Control Desk • Flat {flat_no}", size=16, weight=ft.FontWeight.BOLD, color=NAVY),
                kpi_grid,
                upi_alert_card,
                shortcuts_card,
            ],
        )

    # ==========================================
    # TAB 2: BILLING & APPROVALS
    # ==========================================
    def build_billing_tab():
        header_row = ft.Row(
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
            controls=[
                ft.Text("Billing & Approvals", size=18, weight=ft.FontWeight.BOLD, color=NAVY),
                ft.Row(
                    spacing=6,
                    controls=[
                        ft.OutlinedButton("Offline", height=36, on_click=open_offline_payment_dialog),
                        ft.ElevatedButton(
                            "+ Generate",
                            bgcolor=NAVY,
                            color=WHITE,
                            height=36,
                            on_click=open_generate_invoices_dialog,
                        ),
                    ],
                ),
            ],
        )

        pending_cards = []
        for u in state["pending_upi"]:
            pending_cards.append(
                ft.Container(
                    bgcolor=WHITE,
                    padding=16,
                    border_radius=14,
                    border=box_border(BORDER, 1),
                    content=ft.Column(
                        spacing=8,
                        controls=[
                            ft.Text(f"Pending Payment Verification", size=13, weight=ft.FontWeight.BOLD, color=AMBER_TEXT),
                            ft.Text(f"Flat {u['flat']} • ₹{u['amount']:,}", size=17, weight=ft.FontWeight.BOLD, color=NAVY),
                            ft.Text(f"{u['month']} • {u['member']}", size=12, color=TEXT_MUTED),
                            ft.Text(f"UTR: {u['utr']} • {u['date']}", size=12, color=NAVY),
                            ft.Row(
                                spacing=10,
                                controls=[
                                    ft.ElevatedButton(
                                        content=ft.Text("Approve Receipt", size=13, weight=ft.FontWeight.BOLD, color=WHITE),
                                        bgcolor=EMERALD,
                                        expand=True,
                                        height=42,
                                        style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=10)),
                                        on_click=lambda e, item=u: handle_upi_decision(item, True),
                                    ),
                                    ft.OutlinedButton(
                                        content=ft.Text("Reject", size=13, weight=ft.FontWeight.BOLD, color=NAVY),
                                        expand=True,
                                        height=42,
                                        style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=10)),
                                        on_click=lambda e, item=u: handle_upi_decision(item, False),
                                    ),
                                ],
                            ),
                        ],
                    ),
                )
            )

        inv_rows = []
        for inv in state["invoices"]:
            inv_rows.append(
                ft.Container(
                    padding=ft.Padding(0, 8, 0, 8),
                    border=ft.Border(bottom=ft.BorderSide(1, BORDER)),
                    content=ft.Row(
                        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                        controls=[
                            ft.Column(
                                spacing=2,
                                controls=[
                                    ft.Text(f"{inv['flat']} • {inv['month']}", size=14, weight=ft.FontWeight.BOLD, color=NAVY),
                                    ft.Text(f"₹{inv['amount']:,} • {inv['member']} ({inv['mode']})", size=12, color=TEXT_MUTED),
                                ],
                            ),
                            status_pill(inv["status"]),
                        ],
                    ),
                )
            )

        all_inv_card = ft.Container(
            bgcolor=WHITE,
            padding=16,
            border_radius=14,
            border=box_border(BORDER, 1),
            content=ft.Column(
                spacing=4,
                controls=[
                    ft.Text(f"All Maintenance Invoices ({len(state['invoices'])})", size=15, weight=ft.FontWeight.BOLD, color=NAVY),
                    *inv_rows,
                ],
            ),
        )

        return ft.Column(spacing=14, controls=[header_row, *pending_cards, all_inv_card])

    # ==========================================
    # TAB 3: MEMBERS & FLATS
    # ==========================================
    def build_members_tab():
        q = state["member_search"].lower().strip()
        flt = state["member_filter"]

        filtered = []
        for m in state["members"]:
            if flt == "Owners" and m["type"] != "Owner":
                continue
            if flt == "Tenants" and m["type"] != "Tenant":
                continue
            if q and (q not in m["flat"].lower() and q not in m["name"].lower() and q not in m["mobile"]):
                continue
            filtered.append(m)

        chips = []
        owners_cnt = sum(1 for m in state["members"] if m["type"] == "Owner")
        tenants_cnt = sum(1 for m in state["members"] if m["type"] == "Tenant")
        chip_labels = [
            ("All", f"All ({len(state['members'])})"),
            ("Owners", f"Owners ({owners_cnt})"),
            ("Tenants", f"Tenants ({tenants_cnt})"),
        ]
        for key, lbl in chip_labels:
            active = flt == key
            chips.append(
                ft.Container(
                    bgcolor=NAVY if active else WHITE,
                    padding=ft.Padding(12, 7, 12, 7),
                    border_radius=20,
                    border=box_border(NAVY if active else BORDER, 1),
                    on_click=lambda e, k=key: (state.update({"member_filter": k}), refresh()),
                    content=ft.Text(lbl, size=12, weight=ft.FontWeight.W_600, color=WHITE if active else NAVY),
                )
            )

        cards = []
        for m in filtered:
            def toggle_member(ev, mem=m):
                mem["active"] = not mem["active"]
                toast(f"Flat {mem['flat']} marked {'Active' if mem['active'] else 'Inactive'}")
                refresh()

            cards.append(
                ft.Container(
                    bgcolor=WHITE,
                    padding=14,
                    border_radius=14,
                    border=box_border(BORDER, 1),
                    content=ft.Row(
                        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                        controls=[
                            ft.Column(
                                spacing=3,
                                controls=[
                                    ft.Text(f"{m['flat']} • {m['name']}", size=15, weight=ft.FontWeight.BOLD, color=NAVY),
                                    ft.Text(f"{m['role']} • {m['type']} • {m['mobile']}", size=12, color=TEXT_MUTED),
                                ],
                            ),
                            ft.Container(
                                on_click=toggle_member,
                                tooltip="Tap to toggle Active/Inactive",
                                content=status_pill("Active" if m["active"] else "Inactive"),
                            ),
                        ],
                    ),
                )
            )

        return ft.Column(
            spacing=12,
            controls=[
                ft.Row(
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    controls=[
                        ft.Text(f"Members & Flats ({len(state['members'])})", size=18, weight=ft.FontWeight.BOLD, color=NAVY),
                        ft.ElevatedButton("+ Add Member", bgcolor=NAVY, color=WHITE, height=38, on_click=open_add_member_dialog),
                    ],
                ),
                ft.TextField(
                    value=state["member_search"],
                    hint_text="Search flat, name, or mobile...",
                    prefix_icon="search",
                    border_radius=12,
                    border_color=BORDER,
                    bgcolor=WHITE,
                    text_size=14,
                    on_change=lambda e: (state.update({"member_search": e.control.value or ""}), refresh()),
                ),
                ft.Row(spacing=8, controls=chips),
                *cards,
            ],
        )

    # ==========================================
    # TAB 4: OPERATIONS (BOOKINGS, EXPENSES, POLLS)
    # ==========================================
    def build_operations_tab():
        sub = state["ops_subtab"]

        def seg_btn(key: str, label: str):
            active = sub == key
            return ft.Container(
                expand=True,
                height=36,
                bgcolor=NAVY if active else "transparent",
                border_radius=18,
                alignment=ft.Alignment(0, 0),
                on_click=lambda e, k=key: (state.update({"ops_subtab": k}), refresh()),
                content=ft.Text(label, size=12, weight=ft.FontWeight.BOLD, color=WHITE if active else TEXT_MUTED),
            )

        toggle = ft.Container(
            bgcolor=GRAY_BG,
            padding=4,
            border_radius=22,
            content=ft.Row(
                spacing=4,
                controls=[
                    seg_btn("Bookings", f"Bookings ({len(state['bookings'])})"),
                    seg_btn("Expenses", "Expenses"),
                    seg_btn("Polls", "Polls & Notices"),
                ],
            ),
        )

        if sub == "Bookings":
            b_cards = []
            for b in state["bookings"]:
                tf_rem = ft.TextField(
                    value=b["remark"],
                    hint_text="Optional committee remark...",
                    border_radius=10,
                    border_color=BORDER,
                    bgcolor=CANVAS,
                    text_size=12,
                )

                def decide_booking(ev, item=b, approve=True, rem_field=tf_rem):
                    item["status"] = "Approved" if approve else "Rejected"
                    item["remark"] = (rem_field.value or "").strip() or ("Approved by Committee." if approve else "Slot unavailable.")
                    toast(f"Booking for Flat {item['flat']} {item['status']}!")
                    refresh()

                action_row = (
                    ft.Column(
                        spacing=8,
                        controls=[
                            tf_rem,
                            ft.Row(
                                spacing=10,
                                controls=[
                                    ft.ElevatedButton(
                                        content=ft.Text("Approve", size=13, weight=ft.FontWeight.BOLD, color=WHITE),
                                        bgcolor=EMERALD,
                                        expand=True,
                                        height=42,
                                        on_click=lambda e, it=b, rf=tf_rem: decide_booking(e, it, True, rf),
                                    ),
                                    ft.OutlinedButton(
                                        content=ft.Text("Reject", size=13, weight=ft.FontWeight.BOLD, color=RED_TEXT),
                                        expand=True,
                                        height=42,
                                        on_click=lambda e, it=b, rf=tf_rem: decide_booking(e, it, False, rf),
                                    ),
                                ],
                            ),
                        ],
                    )
                    if b["status"] == "Pending"
                    else ft.Text(f"Remark: {b['remark']}", size=12, color=EMERALD)
                )

                b_cards.append(
                    ft.Container(
                        bgcolor=WHITE,
                        padding=16,
                        border_radius=14,
                        border=box_border(BORDER, 1),
                        content=ft.Column(
                            spacing=6,
                            controls=[
                                ft.Row(
                                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                                    controls=[
                                        ft.Text(f"{b['amenity']} • Flat {b['flat']}", size=15, weight=ft.FontWeight.BOLD, color=NAVY),
                                        status_pill(b["status"]),
                                    ],
                                ),
                                ft.Text(f"{b['member']} • {b['date']} • {b['guests']} • {b['fee']}", size=12, color=TEXT_MUTED),
                                ft.Text(f"Purpose: {b['purpose']}", size=12, color=NAVY),
                                action_row,
                            ],
                        ),
                    )
                )
            return ft.Column(spacing=14, controls=[toggle, *b_cards])

        if sub == "Expenses":
            total_exp = sum(x["amount"] for x in state["expenses"])

            def open_log_expense(ev):
                tf_etitle = ft.TextField(hint_text="Vendor / Expense Title", border_radius=10, text_size=13)
                tf_ecat = ft.TextField(value="Maintenance", label="Category", border_radius=10, text_size=13)
                tf_eamt = ft.TextField(hint_text="Amount in ₹", keyboard_type=ft.KeyboardType.NUMBER, border_radius=10, text_size=13)

                def save_exp(e2):
                    t = (tf_etitle.value or "").strip()
                    try:
                        a = int(tf_eamt.value or "0")
                    except ValueError:
                        a = 0
                    if not t or a <= 0:
                        toast("Valid Title ane Amount nakho!", is_error=True)
                        return
                    state["expenses"].insert(
                        0,
                        {"title": t, "cat": tf_ecat.value or "General", "date": datetime.now().strftime("%d %b %Y"), "amount": a},
                    )
                    close_dialog(dlg)
                    toast(f"Logged ₹{a:,} expense!")
                    refresh()

                dlg = ft.AlertDialog(
                    title=ft.Text("Log Society Expense", weight=ft.FontWeight.BOLD, color=NAVY),
                    content=ft.Column(tight=True, spacing=10, controls=[tf_etitle, tf_ecat, tf_eamt]),
                    actions=[
                        ft.TextButton("Cancel", on_click=lambda e2: close_dialog(dlg)),
                        ft.ElevatedButton("Save Voucher", bgcolor=NAVY, color=WHITE, on_click=save_exp),
                    ],
                )
                open_dialog(dlg)

            summary = ft.Container(
                bgcolor=WHITE,
                padding=16,
                border_radius=14,
                border=box_border(BORDER, 1),
                content=ft.Row(
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    controls=[
                        ft.Column(
                            spacing=2,
                            controls=[
                                ft.Text("Total Society Expenses", size=12, color=TEXT_MUTED),
                                ft.Text(f"₹{total_exp:,}", size=24, weight=ft.FontWeight.BOLD, color=NAVY),
                            ],
                        ),
                        ft.ElevatedButton("+ Log Expense", bgcolor=NAVY, color=WHITE, height=40, on_click=open_log_expense),
                    ],
                ),
            )

            e_cards = [
                ft.Container(
                    bgcolor=WHITE,
                    padding=14,
                    border_radius=14,
                    border=box_border(BORDER, 1),
                    content=ft.Row(
                        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                        controls=[
                            ft.Column(
                                spacing=2,
                                controls=[
                                    ft.Text(x["title"], size=14, weight=ft.FontWeight.BOLD, color=NAVY),
                                    ft.Text(f"{x['cat']} • {x['date']}", size=12, color=TEXT_MUTED),
                                ],
                            ),
                            ft.Text(f"₹{x['amount']:,}", size=15, weight=ft.FontWeight.BOLD, color=NAVY),
                        ],
                    ),
                )
                for x in state["expenses"]
            ]
            return ft.Column(spacing=12, controls=[toggle, summary, *e_cards])

        # Sub == "Polls" (Polls & Notices)
        tf_poll = ft.TextField(hint_text="New AGM Resolution / Poll Question...", border_radius=10, bgcolor=WHITE, text_size=13)
        tf_notice = ft.TextField(hint_text="Publish Notice to all Flats...", border_radius=10, bgcolor=WHITE, text_size=13)

        def publish_poll(ev):
            q = (tf_poll.value or "").strip()
            if not q:
                toast("Poll question nakho!", is_error=True)
                return
            state["polls"].insert(0, {"title": q, "status": "Open", "votes": "0 Votes Cast"})
            toast("New AGM Poll published to all flats!")
            refresh()

        def publish_notice(ev):
            n = (tf_notice.value or "").strip()
            if not n:
                toast("Notice text nakho!", is_error=True)
                return
            state["notices"].insert(0, {"tag": f"NOTICE • {datetime.now().strftime('%d %b %Y').upper()}", "text": n})
            toast("Society Notice published!")
            refresh()

        create_card = ft.Container(
            bgcolor=WHITE,
            padding=16,
            border_radius=14,
            border=box_border(BORDER, 1),
            content=ft.Column(
                spacing=10,
                controls=[
                    ft.Text("Publish AGM Poll or Notice", size=16, weight=ft.FontWeight.BOLD, color=NAVY),
                    tf_poll,
                    ft.ElevatedButton("Publish AGM Poll", bgcolor=NAVY, color=WHITE, width=400, height=42, on_click=publish_poll),
                    ft.Divider(height=8, color=BORDER),
                    tf_notice,
                    ft.ElevatedButton("Publish Society Notice", bgcolor=EMERALD, color=WHITE, width=400, height=42, on_click=publish_notice),
                ],
            ),
        )

        poll_items = [
            ft.Container(
                bgcolor=WHITE,
                padding=14,
                border_radius=14,
                border=box_border(BORDER, 1),
                content=ft.Column(
                    spacing=4,
                    controls=[
                        ft.Row(
                            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                            controls=[ft.Text("AGM POLL", size=11, weight=ft.FontWeight.BOLD, color=EMERALD), status_pill(p["status"])],
                        ),
                        ft.Text(p["title"], size=14, weight=ft.FontWeight.BOLD, color=NAVY),
                        ft.Text(p["votes"], size=12, color=TEXT_MUTED),
                    ],
                ),
            )
            for p in state["polls"]
        ]

        return ft.Column(spacing=12, controls=[toggle, create_card, *poll_items])

    # ==========================================
    # TAB 5: MORE (BANK RULES, GUARDS & CA AUDIT)
    # ==========================================
    def build_more_tab():
        r = state["rules"]
        rules_card = ft.Container(
            bgcolor=WHITE,
            padding=16,
            border_radius=14,
            border=box_border(BORDER, 1),
            content=ft.Column(
                spacing=6,
                controls=[
                    ft.Row(
                        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                        controls=[
                            ft.Text("Bank & Billing Rules", size=16, weight=ft.FontWeight.BOLD, color=NAVY),
                            ft.TextButton("Edit Rules >", on_click=open_edit_rules_dialog),
                        ],
                    ),
                    ft.Text(f"{r['bank']} • A/C: {r['account']}", size=13, color=NAVY),
                    ft.Text(f"UPI: {r['upi']}", size=13, color=EMERALD, weight=ft.FontWeight.W_600),
                    ft.Text(f"Monthly: ₹{r['monthly_fee']:,} • Late Penalty: ₹{r['penalty_per_day']}/day", size=12, color=TEXT_MUTED),
                ],
            ),
        )

        guard_rows = []
        for g in state["guards"]:
            def toggle_guard(ev, gd=g):
                gd["active"] = not gd["active"]
                toast(f"Guard {gd['name']} {'Activated' if gd['active'] else 'Deactivated'}")
                refresh()

            guard_rows.append(
                ft.Row(
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    controls=[
                        ft.Text(f"{g['name']} • {g['gate']} (PIN: {g['pin']})", size=13, color=NAVY),
                        ft.Container(
                            on_click=toggle_guard,
                            content=status_pill("Active" if g["active"] else "Inactive"),
                        ),
                    ],
                )
            )

        guards_card = ft.Container(
            bgcolor=WHITE,
            padding=16,
            border_radius=14,
            border=box_border(BORDER, 1),
            content=ft.Column(
                spacing=10,
                controls=[
                    ft.Text(f"Gate & Security Guards ({len(state['guards'])})", size=16, weight=ft.FontWeight.BOLD, color=NAVY),
                    *guard_rows,
                    ft.TextButton("+ Add Security Guard", on_click=open_add_guard_dialog),
                ],
            ),
        )

        audit_card = ft.Container(
            bgcolor=WHITE,
            padding=16,
            border_radius=14,
            border=box_border(BORDER, 1),
            content=ft.Column(
                spacing=10,
                controls=[
                    ft.Text("CSV Import & CA Audit", size=16, weight=ft.FontWeight.BOLD, color=NAVY),
                    ft.ElevatedButton(
                        content=ft.Text("1-Click CA Audit Summary", size=14, weight=ft.FontWeight.BOLD, color=WHITE),
                        bgcolor=EMERALD,
                        width=400,
                        height=46,
                        style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=12)),
                        on_click=show_ca_audit_summary,
                    ),
                    ft.OutlinedButton(
                        content=ft.Text(f"Export {len(state['invoices'])} Society Ledgers (CSV)", size=13, weight=ft.FontWeight.BOLD, color=NAVY),
                        width=400,
                        height=44,
                        style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=12)),
                        on_click=export_csv_ledgers,
                    ),
                ],
            ),
        )

        signout_btn = ft.ElevatedButton(
            content=ft.Text("Sign Out", size=14, weight=ft.FontWeight.BOLD, color=WHITE),
            bgcolor="#B91C1C",
            width=400,
            height=46,
            style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=12)),
            on_click=lambda e: on_logout(),
        )

        return ft.Column(spacing=14, controls=[rules_card, guards_card, audit_card, signout_btn])

    # ==========================================
    # MAIN RENDER LOOP (TOP BAR + 5 BOTTOM TABS)
    # ==========================================
    def refresh():
        page.clean()
        initials = "".join([p[0] for p in admin_name.split()[:2]]).upper() or "RD"

        top_bar = ft.Container(
            bgcolor=WHITE,
            padding=ft.Padding(16, 12, 16, 12),
            border=ft.Border(bottom=ft.BorderSide(1, BORDER)),
            content=ft.Row(
                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                controls=[
                    ft.Column(
                        spacing=1,
                        controls=[
                            ft.Text("PARISAR", size=20, weight=ft.FontWeight.BOLD, color=NAVY),
                            ft.Text(society, size=11, color=TEXT_MUTED),
                        ],
                    ),
                    ft.Row(
                        spacing=8,
                        controls=[
                            status_pill("Smart Gate"),
                            ft.Container(
                                width=36,
                                height=36,
                                bgcolor=NAVY,
                                border_radius=18,
                                alignment=ft.Alignment(0, 0),
                                on_click=lambda e: (state.update({"tab": "More"}), refresh()),
                                content=ft.Text(initials, size=12, weight=ft.FontWeight.BOLD, color=WHITE),
                            ),
                        ],
                    ),
                ],
            ),
        )

        tab_map = {
            "Overview": build_overview_tab,
            "Billing": build_billing_tab,
            "Members": build_members_tab,
            "Operations": build_operations_tab,
            "More": build_more_tab,
        }

        body_scroll = ft.Container(
            expand=True,
            padding=16,
            content=ft.Column(scroll=ft.ScrollMode.AUTO, controls=[tab_map[state["tab"]]()]),
        )

        nav_items = [
            ("Overview", "dashboard"),
            ("Billing", "receipt_long"),
            ("Members", "groups"),
            ("Operations", "build_circle"),
            ("More", "settings"),
        ]
        nav_controls = []
        for label, icon_name in nav_items:
            active = state["tab"] == label
            nav_controls.append(
                ft.Container(
                    expand=True,
                    padding=ft.Padding(0, 8, 0, 8),
                    on_click=lambda e, l=label: (state.update({"tab": l}), refresh()),
                    content=ft.Column(
                        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                        spacing=3,
                        controls=[
                            ft.Icon(name=icon_name, size=21, color=NAVY if active else TEXT_MUTED),
                            ft.Text(
                                label,
                                size=10,
                                weight=ft.FontWeight.BOLD if active else ft.FontWeight.W_500,
                                color=NAVY if active else TEXT_MUTED,
                            ),
                        ],
                    ),
                )
            )

        bottom_nav = ft.Container(
            bgcolor=WHITE,
            border=ft.Border(top=ft.BorderSide(1, BORDER)),
            content=ft.Row(controls=nav_controls),
        )

        page.add(ft.Column(expand=True, spacing=0, controls=[top_bar, body_scroll, bottom_nav]))
        page.update()

    refresh()