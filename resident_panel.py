import random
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
    if status in ["Paid", "Pre-Approved", "Approved", "Open"]:
        bg, fg = MINT_BG, MINT_TEXT
    elif status in ["Partial", "Pending", "Verification Pending"]:
        bg, fg = AMBER_BG, AMBER_TEXT
    elif status == "Unpaid":
        bg, fg = RED_BG, RED_TEXT
    else:
        bg, fg = GRAY_BG, TEXT_MUTED

    return ft.Container(
        bgcolor=bg,
        padding=ft.Padding(10, 4, 10, 4),
        border_radius=20,
        content=ft.Text(status, size=11, weight=ft.FontWeight.BOLD, color=fg),
    )


def render_resident_app(page: ft.Page, resident_name: str, flat_no: str, society: str, on_logout):
    page.clean()
    page.bgcolor = CANVAS
    page.scroll = None

    state = {
        "tab": "Home",
        "dues_subtab": "Pay",
        "society_subtab": "Polls",
        "selected_poll_option": 0,
        "has_voted": False,
        "poll_votes": [2, 0, 0],
        "invoices": [
            {"id": "INV-NOV26", "month": "Nov 2026 Maintenance", "amount": 6625, "breakdown": "₹6,500 + Penalty ₹125", "status": "Unpaid", "utr": ""},
            {"id": "INV-OCT26", "month": "Oct 2026 Maintenance", "amount": 6500, "breakdown": "Balance ₹2,000 Pending", "status": "Partial", "utr": "UPI-41092831"},
            {"id": "INV-SEP26", "month": "Sep 2026 Maintenance", "amount": 6500, "breakdown": "Paid on 04 Sep 2026", "status": "Paid", "utr": "UPI-39847120"},
        ],
        "guests": [
            {"name": "Rohan Mehta", "category": "GUEST", "pin": "4829", "status": "Pre-Approved", "meta": "Valid till 02-12-2026"},
            {"name": "Santosh Kumar", "category": "DELIVERY", "pin": "", "status": "Checked Out", "meta": "Amazon Logistics • Out: 06:55 PM"},
        ],
        "bookings": [
            {
                "amenity": "Clubhouse Banquet Hall",
                "date": "06 Dec 2026",
                "guests": "45 guests",
                "fee": "₹3,500",
                "purpose": "10th Anniversary Dinner",
                "status": "Approved",
                "note": "Approved. Music stops by 9:45 PM.",
            }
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

    def outstanding_amount():
        total = 0
        for inv in state["invoices"]:
            if inv["status"] == "Unpaid":
                total += inv["amount"]
        return total

    # ==========================================
    # TAB 1: HOME (RESIDENT DASHBOARD)
    # ==========================================
    def build_home_tab():
        due = outstanding_amount()

        due_card = ft.Container(
            bgcolor=WHITE,
            padding=18,
            border_radius=14,
            border=box_border(BORDER, 1),
            content=ft.Column(
                spacing=10,
                controls=[
                    ft.Text("My Outstanding Maintenance Dues", size=14, weight=ft.FontWeight.W_600, color=TEXT_MUTED),
                    ft.Text(
                        f"₹{due:,}" if due > 0 else "₹0 (All Clear)",
                        size=30,
                        weight=ft.FontWeight.BOLD,
                        color=NAVY if due > 0 else EMERALD,
                    ),
                    ft.Text(
                        "Nov 2026: ₹6,500 + Penalty ₹125" if due > 0 else "Payment proof submitted for verification",
                        size=12,
                        color=TEXT_MUTED,
                    ),
                    ft.ElevatedButton(
                        content=ft.Row(
                            alignment=ft.MainAxisAlignment.CENTER,
                            spacing=8,
                            controls=[
                                ft.Icon(name="qr_code_2", color=WHITE, size=20),
                                ft.Text("Pay via UPI QR", size=14, weight=ft.FontWeight.BOLD, color=WHITE),
                            ],
                        ),
                        bgcolor=EMERALD,
                        width=400,
                        height=48,
                        style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=12)),
                        on_click=lambda e: (state.update({"tab": "Pay Dues", "dues_subtab": "Pay"}), refresh()),
                    ),
                ],
            ),
        )

        inv_rows = []
        for inv in state["invoices"][:2]:
            inv_rows.append(
                ft.Row(
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    controls=[
                        ft.Column(
                            spacing=2,
                            controls=[
                                ft.Text(inv["month"], size=14, weight=ft.FontWeight.W_600, color=NAVY),
                                ft.Text(f"₹{inv['amount']:,}", size=13, color=TEXT_MUTED),
                            ],
                        ),
                        status_pill(inv["status"]),
                    ],
                )
            )

        invoices_card = ft.Container(
            bgcolor=WHITE,
            padding=16,
            border_radius=14,
            border=box_border(BORDER, 1),
            content=ft.Column(
                spacing=12,
                controls=[
                    ft.Row(
                        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                        controls=[
                            ft.Text(f"Recent Invoices - Flat {flat_no}", size=15, weight=ft.FontWeight.BOLD, color=NAVY),
                            ft.TextButton(
                                "Full Passbook >",
                                on_click=lambda e: (state.update({"tab": "Pay Dues", "dues_subtab": "Passbook"}), refresh()),
                            ),
                        ],
                    ),
                    *inv_rows,
                ],
            ),
        )

        notices_card = ft.Container(
            bgcolor=WHITE,
            padding=16,
            border_radius=14,
            border=box_border(BORDER, 1),
            content=ft.Column(
                spacing=10,
                controls=[
                    ft.Text("Society Notices", size=16, weight=ft.FontWeight.BOLD, color=NAVY),
                    ft.Container(
                        bgcolor=CANVAS,
                        padding=12,
                        border_radius=10,
                        border=box_border(BORDER, 1),
                        content=ft.Column(
                            spacing=4,
                            controls=[
                                ft.Text("AGM • 18 NOV 2026", size=11, weight=ft.FontWeight.BOLD, color=EMERALD),
                                ft.Text("Annual General Meeting — Sun, 29 Nov at 10:30 AM in Clubhouse.", size=13, color=NAVY),
                            ],
                        ),
                    ),
                    ft.Container(
                        bgcolor=CANVAS,
                        padding=12,
                        border_radius=10,
                        border=box_border(BORDER, 1),
                        content=ft.Column(
                            spacing=4,
                            controls=[
                                ft.Text("MAINTENANCE • 22 NOV 2026", size=11, weight=ft.FontWeight.BOLD, color=AMBER_TEXT),
                                ft.Text("Overhead Water Tank Cleaning — Water supply paused Thu 10 AM–2 PM.", size=13, color=NAVY),
                            ],
                        ),
                    ),
                ],
            ),
        )

        return ft.Column(
            spacing=14,
            controls=[
                ft.Text(f"Welcome, {resident_name} • Flat {flat_no}", size=16, weight=ft.FontWeight.BOLD, color=NAVY),
                due_card,
                invoices_card,
                notices_card,
            ],
        )

    # ==========================================
    # TAB 2: PAY DUES (UPI QR & MY PASSBOOK)
    # ==========================================
    def build_pay_dues_tab():
        is_pay = state["dues_subtab"] == "Pay"

        toggle = ft.Container(
            bgcolor=GRAY_BG,
            padding=4,
            border_radius=24,
            content=ft.Row(
                spacing=4,
                controls=[
                    ft.Container(
                        expand=True,
                        height=38,
                        bgcolor=NAVY if is_pay else "transparent",
                        border_radius=20,
                        alignment=ft.Alignment(0, 0),
                        on_click=lambda e: (state.update({"dues_subtab": "Pay"}), refresh()),
                        content=ft.Text("Pay Maintenance", size=12, weight=ft.FontWeight.BOLD, color=WHITE if is_pay else TEXT_MUTED),
                    ),
                    ft.Container(
                        expand=True,
                        height=38,
                        bgcolor=NAVY if not is_pay else "transparent",
                        border_radius=20,
                        alignment=ft.Alignment(0, 0),
                        on_click=lambda e: (state.update({"dues_subtab": "Passbook"}), refresh()),
                        content=ft.Text("My Passbook", size=12, weight=ft.FontWeight.BOLD, color=WHITE if not is_pay else TEXT_MUTED),
                    ),
                ],
            ),
        )

        if not is_pay:
            passbook_cards = []
            for inv in state["invoices"]:
                passbook_cards.append(
                    ft.Container(
                        bgcolor=WHITE,
                        padding=14,
                        border_radius=14,
                        border=box_border(BORDER, 1),
                        content=ft.Column(
                            spacing=6,
                            controls=[
                                ft.Row(
                                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                                    controls=[
                                        ft.Text(inv["month"], size=15, weight=ft.FontWeight.BOLD, color=NAVY),
                                        status_pill(inv["status"]),
                                    ],
                                ),
                                ft.Text(f"Amount: ₹{inv['amount']:,} • {inv['breakdown']}", size=13, color=TEXT_MUTED),
                                ft.Text(f"Ref / UTR: {inv['utr'] or 'Not submitted yet'}", size=12, color=NAVY),
                            ],
                        ),
                    )
                )
            return ft.Column(spacing=14, controls=[toggle, *passbook_cards])

        def copy_upi(e):
            page.set_clipboard("florencia.chs@hdfcbank")
            toast("UPI ID copied: florencia.chs@hdfcbank")

        qr_card = ft.Container(
            bgcolor=WHITE,
            padding=16,
            border_radius=14,
            border=box_border(BORDER, 1),
            content=ft.Column(
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                spacing=10,
                controls=[
                    ft.Row(
                        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                        controls=[ft.Text("Direct-to-Society UPI QR", size=16, weight=ft.FontWeight.BOLD, color=NAVY)],
                    ),
                    ft.Container(
                        width=140,
                        height=140,
                        bgcolor=CANVAS,
                        border_radius=12,
                        border=box_border(NAVY, 2),
                        alignment=ft.Alignment(0, 0),
                        content=ft.Column(
                            alignment=ft.MainAxisAlignment.CENTER,
                            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                            spacing=4,
                            controls=[
                                ft.Icon(name="qr_code_2", size=88, color=NAVY),
                                ft.Text("SCAN & PAY", size=10, weight=ft.FontWeight.BOLD, color=EMERALD),
                            ],
                        ),
                    ),
                    ft.Row(
                        alignment=ft.MainAxisAlignment.CENTER,
                        spacing=8,
                        controls=[
                            ft.Text("florencia.chs@hdfcbank", size=14, weight=ft.FontWeight.BOLD, color=NAVY),
                            ft.OutlinedButton(
                                content=ft.Text("Copy", size=12, color=NAVY),
                                height=32,
                                on_click=copy_upi,
                            ),
                        ],
                    ),
                    ft.Text("HDFC Bank • A/C: 50200087293401 • IFSC: HDFC0001824", size=11, color=TEXT_MUTED),
                ],
            ),
        )

        dd_invoice = ft.Dropdown(
            value="Nov 2026 Maintenance (₹6,625)",
            border_radius=10,
            border_color=BORDER,
            bgcolor=WHITE,
            text_size=13,
            options=[
                ft.dropdown.Option("Nov 2026 Maintenance (₹6,625)"),
                ft.dropdown.Option("Oct 2026 Balance (₹2,000)"),
            ],
        )
        tf_utr = ft.TextField(
            hint_text="e.g. 432981047291",
            keyboard_type=ft.KeyboardType.NUMBER,
            border_radius=10,
            border_color=BORDER,
            bgcolor=WHITE,
            text_size=14,
        )
        tf_note = ft.TextField(
            hint_text="Receipt screenshot filename / remark (Optional)",
            border_radius=10,
            border_color=BORDER,
            bgcolor=WHITE,
            text_size=13,
        )

        def submit_proof(e):
            utr = (tf_utr.value or "").strip()
            if len(utr) < 6:
                toast("Valid 12-digit UPI Transaction ID / UTR nakho!", is_error=True)
                return
            state["invoices"][0]["status"] = "Verification Pending"
            state["invoices"][0]["utr"] = f"UTR-{utr}"
            toast("Payment Proof submitted! Committee will verify shortly.")
            state["dues_subtab"] = "Passbook"
            refresh()

        proof_card = ft.Container(
            bgcolor=WHITE,
            padding=16,
            border_radius=14,
            border=box_border(BORDER, 1),
            content=ft.Column(
                spacing=10,
                controls=[
                    ft.Text("Submit Payment Proof", size=16, weight=ft.FontWeight.BOLD, color=NAVY),
                    ft.Text("Select Invoice", size=12, weight=ft.FontWeight.BOLD, color=NAVY),
                    dd_invoice,
                    ft.Text("UPI Transaction ID / UTR", size=12, weight=ft.FontWeight.BOLD, color=NAVY),
                    tf_utr,
                    ft.Text("Payment Screenshot / Reference", size=12, weight=ft.FontWeight.BOLD, color=NAVY),
                    tf_note,
                    ft.ElevatedButton(
                        content=ft.Text("Submit Payment Proof (₹6,625)", size=14, weight=ft.FontWeight.BOLD, color=WHITE),
                        bgcolor=EMERALD,
                        width=400,
                        height=48,
                        style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=12)),
                        on_click=submit_proof,
                    ),
                ],
            ),
        )

        return ft.Column(spacing=14, controls=[toggle, qr_card, proof_card])

    # ==========================================
    # TAB 3: GUESTS (4-DIGIT PIN GENERATOR)
    # ==========================================
    def build_guests_tab():
        tf_gname = ft.TextField(hint_text="e.g. Siddharth Verma", border_radius=10, border_color=BORDER, bgcolor=WHITE, text_size=14)
        tf_gmobile = ft.TextField(
            hint_text="10-digit mobile",
            keyboard_type=ft.KeyboardType.PHONE,
            border_radius=10,
            border_color=BORDER,
            bgcolor=WHITE,
            text_size=14,
        )
        dd_gcat = ft.Dropdown(
            value="Guest",
            expand=True,
            border_radius=10,
            border_color=BORDER,
            bgcolor=WHITE,
            text_size=13,
            options=[
                ft.dropdown.Option("Guest"),
                ft.dropdown.Option("Delivery"),
                ft.dropdown.Option("Cab / Auto"),
                ft.dropdown.Option("Service Staff"),
            ],
        )
        tf_gvalid = ft.TextField(value="02-12-2026", expand=True, border_radius=10, border_color=BORDER, bgcolor=WHITE, text_size=13)

        def generate_pin(e):
            gname = (tf_gname.value or "").strip()
            if not gname:
                toast("Guest nu naam nakho!", is_error=True)
                return
            pin = str(random.randint(1000, 9999))
            cat = (dd_gcat.value or "Guest").upper()
            state["guests"].insert(
                0,
                {
                    "name": gname,
                    "category": cat,
                    "pin": pin,
                    "status": "Pre-Approved",
                    "meta": f"Valid till {tf_gvalid.value}",
                },
            )
            toast(f"Passcode {pin} generated for {gname}!")
            refresh()

        gen_card = ft.Container(
            bgcolor=WHITE,
            padding=16,
            border_radius=14,
            border=box_border(BORDER, 1),
            content=ft.Column(
                spacing=10,
                controls=[
                    ft.Text("Pre-Approve Guest Passcode", size=17, weight=ft.FontWeight.BOLD, color=NAVY),
                    ft.Text(f"Generate an instant 4-digit PIN for Flat {flat_no}", size=12, color=TEXT_MUTED),
                    ft.Text("Guest / Visitor Name", size=12, weight=ft.FontWeight.BOLD, color=NAVY),
                    tf_gname,
                    ft.Text("Mobile Number", size=12, weight=ft.FontWeight.BOLD, color=NAVY),
                    tf_gmobile,
                    ft.Row(spacing=8, controls=[dd_gcat, tf_gvalid]),
                    ft.ElevatedButton(
                        content=ft.Text("Generate 4-Digit Passcode", size=14, weight=ft.FontWeight.BOLD, color=WHITE),
                        bgcolor=EMERALD,
                        width=400,
                        height=48,
                        style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=12)),
                        on_click=generate_pin,
                    ),
                ],
            ),
        )

        log_rows = []
        for g in state["guests"]:
            def share_pin(ev, guest=g):
                msg = f"PARISAR Gate Pass for Flat {flat_no} ({society}): Use PIN {guest['pin']} at Main Gate."
                page.set_clipboard(msg)
                toast(f"PIN {guest['pin']} copied to share on WhatsApp!")

            pin_row = (
                ft.Row(
                    spacing=8,
                    controls=[
                        ft.Text(f"PIN: {g['pin']}", size=14, weight=ft.FontWeight.BOLD, color=NAVY),
                        ft.IconButton(icon="share", icon_size=18, icon_color=EMERALD, on_click=share_pin),
                    ],
                )
                if g["pin"]
                else ft.Text(g["meta"], size=12, color=TEXT_MUTED)
            )

            log_rows.append(
                ft.Container(
                    padding=ft.Padding(0, 8, 0, 8),
                    border=ft.Border(bottom=ft.BorderSide(1, BORDER)),
                    content=ft.Row(
                        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                        controls=[
                            ft.Column(
                                spacing=2,
                                controls=[
                                    ft.Text(f"{g['name']} • {g['category']}", size=14, weight=ft.FontWeight.BOLD, color=NAVY),
                                    pin_row,
                                ],
                            ),
                            status_pill(g["status"]),
                        ],
                    ),
                )
            )

        log_card = ft.Container(
            bgcolor=WHITE,
            padding=16,
            border_radius=14,
            border=box_border(BORDER, 1),
            content=ft.Column(
                spacing=6,
                controls=[
                    ft.Text(f"Flat {flat_no} Visitor Log ({len(state['guests'])})", size=16, weight=ft.FontWeight.BOLD, color=NAVY),
                    *log_rows,
                ],
            ),
        )

        return ft.Column(spacing=14, controls=[gen_card, log_card])

    # ==========================================
    # TAB 4: SOCIETY (POLLS, EXPENSES, BOOKINGS)
    # ==========================================
    def build_society_tab():
        sub = state["society_subtab"]

        def pill_btn(key: str, label: str):
            active = sub == key
            return ft.Container(
                expand=True,
                height=36,
                bgcolor=NAVY if active else "transparent",
                border_radius=18,
                alignment=ft.Alignment(0, 0),
                on_click=lambda e, k=key: (state.update({"society_subtab": k}), refresh()),
                content=ft.Text(label, size=12, weight=ft.FontWeight.BOLD, color=WHITE if active else TEXT_MUTED),
            )

        toggle = ft.Container(
            bgcolor=GRAY_BG,
            padding=4,
            border_radius=22,
            content=ft.Row(
                spacing=4,
                controls=[
                    pill_btn("Polls", "AGM Polls"),
                    pill_btn("Expenses", "Expenses"),
                    pill_btn("Facility", "Book Facility"),
                ],
            ),
        )

        if sub == "Polls":
            options_text = [
                "Approve Solar Installation from Sinking Fund",
                "Defer to Next FY & Request 3 Additional Quotes",
                "Reject Proposal",
            ]
            total_v = sum(state["poll_votes"]) or 1
            option_cards = []
            for idx, opt_label in enumerate(options_text):
                is_sel = state["selected_poll_option"] == idx
                v_count = state["poll_votes"][idx]
                pct = int((v_count / total_v) * 100)
                option_cards.append(
                    ft.Container(
                        padding=12,
                        border_radius=12,
                        bgcolor=CANVAS if is_sel else WHITE,
                        border=box_border(NAVY if is_sel else BORDER, 2 if is_sel else 1),
                        on_click=lambda e, i=idx: None if state["has_voted"] else (state.update({"selected_poll_option": i}), refresh()),
                        content=ft.Column(
                            spacing=6,
                            controls=[
                                ft.Row(
                                    spacing=8,
                                    controls=[
                                        ft.Icon(
                                            name="radio_button_checked" if is_sel else "radio_button_unchecked",
                                            size=18,
                                            color=NAVY if is_sel else TEXT_MUTED,
                                        ),
                                        ft.Text(f"{opt_label} — {v_count} ({pct}%)", size=13, weight=ft.FontWeight.W_600, color=NAVY, expand=True),
                                    ],
                                ),
                                ft.ProgressBar(value=pct / 100, color=EMERALD, bgcolor=BORDER, height=6),
                            ],
                        ),
                    )
                )

            def cast_vote(e):
                if state["has_voted"]:
                    toast("Tamaro Flat A-102 no vote pehle thi register thai gayo chhe.")
                    return
                state["poll_votes"][state["selected_poll_option"]] += 1
                state["has_voted"] = True
                toast(f"Vote recorded for Flat {flat_no}!")
                refresh()

            poll_card = ft.Container(
                bgcolor=WHITE,
                padding=16,
                border_radius=14,
                border=box_border(BORDER, 1),
                content=ft.Column(
                    spacing=12,
                    controls=[
                        ft.Row(
                            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                            controls=[
                                ft.Text("1-Vote-Per-Flat Governance", size=12, color=TEXT_MUTED),
                                status_pill("Voted" if state["has_voted"] else "Open"),
                            ],
                        ),
                        ft.Text("AGM Resolution 04: Rooftop 40 kW Solar Net-Metering Plant", size=16, weight=ft.FontWeight.BOLD, color=NAVY),
                        ft.Text("Approve ₹18.5 Lakh capital outlay from Sinking Fund", size=13, color=TEXT_MUTED),
                        *option_cards,
                        ft.ElevatedButton(
                            content=ft.Text(
                                f"Vote Submitted for Flat {flat_no} ✓" if state["has_voted"] else f"Submit Vote for Flat {flat_no}",
                                size=14,
                                weight=ft.FontWeight.BOLD,
                                color=WHITE,
                            ),
                            bgcolor=EMERALD if state["has_voted"] else NAVY,
                            width=400,
                            height=48,
                            style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=12)),
                            on_click=cast_vote,
                        ),
                    ],
                ),
            )
            return ft.Column(spacing=14, controls=[toggle, poll_card])

        if sub == "Expenses":
            expenses = [
                ("Security Services Agency", "Nov 2026 Guard Payroll (2 Shifts)", "₹96,000"),
                ("MSEDCL Common Electricity", "Lift, Water Pumps & Corridor Lights", "₹42,350"),
                ("KONE Elevator Annual AMC", "Quarterly Preventive Maintenance", "₹28,500"),
                ("Garden & Housekeeping", "Daily Common Area Cleaning & Staff", "₹34,800"),
            ]
            exp_cards = [
                ft.Container(
                    bgcolor=WHITE,
                    padding=16,
                    border_radius=14,
                    border=box_border(BORDER, 1),
                    content=ft.Column(
                        spacing=4,
                        controls=[
                            ft.Text("Audited Society Expenses (FY 2026-27)", size=13, color=TEXT_MUTED),
                            ft.Text("₹3,19,150", size=26, weight=ft.FontWeight.BOLD, color=NAVY),
                            ft.Text("100% transparent bills verified by Managing Committee", size=12, color=EMERALD),
                        ],
                    ),
                )
            ]
            for title, desc, amt in expenses:
                exp_cards.append(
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
                                        ft.Text(title, size=14, weight=ft.FontWeight.BOLD, color=NAVY),
                                        ft.Text(desc, size=12, color=TEXT_MUTED),
                                    ],
                                ),
                                ft.Text(amt, size=15, weight=ft.FontWeight.BOLD, color=NAVY),
                            ],
                        ),
                    )
                )
            return ft.Column(spacing=12, controls=[toggle, *exp_cards])

        # Sub == "Facility"
        dd_amenity = ft.Dropdown(
            value="Clubhouse Banquet Hall (₹3,500)",
            border_radius=10,
            border_color=BORDER,
            bgcolor=WHITE,
            text_size=13,
            options=[
                ft.dropdown.Option("Clubhouse Banquet Hall (₹3,500)"),
                ft.dropdown.Option("Terrace Party Lawn (₹5,000)"),
                ft.dropdown.Option("Guest Suite Room (₹1,500)"),
            ],
        )
        tf_bdate = ft.TextField(value="15-12-2026", expand=True, border_radius=10, border_color=BORDER, bgcolor=WHITE, text_size=13)
        tf_bguests = ft.TextField(
            value="40",
            expand=True,
            keyboard_type=ft.KeyboardType.NUMBER,
            border_radius=10,
            border_color=BORDER,
            bgcolor=WHITE,
            text_size=13,
        )
        tf_bpurpose = ft.TextField(hint_text="Purpose (e.g. Family Get-Together)", border_radius=10, border_color=BORDER, bgcolor=WHITE, text_size=13)

        def submit_booking(e):
            am = (dd_amenity.value or "").split(" (")[0]
            fee = "₹5,000" if "Lawn" in am else ("₹1,500" if "Guest" in am else "₹3,500")
            state["bookings"].insert(
                0,
                {
                    "amenity": am,
                    "date": tf_bdate.value or "15 Dec 2026",
                    "guests": f"{tf_bguests.value or '30'} guests",
                    "fee": fee,
                    "purpose": tf_bpurpose.value or "Family Event",
                    "status": "Pending",
                    "note": "Awaiting Managing Committee approval.",
                },
            )
            toast("Facility booking request sent to Committee!")
            refresh()

        book_form = ft.Container(
            bgcolor=WHITE,
            padding=16,
            border_radius=14,
            border=box_border(BORDER, 1),
            content=ft.Column(
                spacing=10,
                controls=[
                    ft.Text("Book Society Facility", size=17, weight=ft.FontWeight.BOLD, color=NAVY),
                    ft.Text("Select Amenity", size=12, weight=ft.FontWeight.BOLD, color=NAVY),
                    dd_amenity,
                    ft.Row(spacing=8, controls=[tf_bdate, tf_bguests]),
                    tf_bpurpose,
                    ft.ElevatedButton(
                        content=ft.Text("Submit Booking Request", size=14, weight=ft.FontWeight.BOLD, color=WHITE),
                        bgcolor=NAVY,
                        width=400,
                        height=48,
                        style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=12)),
                        on_click=submit_booking,
                    ),
                ],
            ),
        )

        booking_cards = []
        for b in state["bookings"]:
            booking_cards.append(
                ft.Container(
                    bgcolor=WHITE,
                    padding=14,
                    border_radius=14,
                    border=box_border(BORDER, 1),
                    content=ft.Column(
                        spacing=6,
                        controls=[
                            ft.Row(
                                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                                controls=[
                                    ft.Text(b["amenity"], size=15, weight=ft.FontWeight.BOLD, color=NAVY),
                                    status_pill(b["status"]),
                                ],
                            ),
                            ft.Text(f"{b['date']} • {b['guests']} • {b['fee']}", size=12, color=TEXT_MUTED),
                            ft.Text(f"Purpose: {b['purpose']}", size=12, color=NAVY),
                            ft.Container(
                                bgcolor=MINT_BG if b["status"] == "Approved" else AMBER_BG,
                                padding=8,
                                border_radius=8,
                                content=ft.Text(
                                    f"Committee Note: {b['note']}",
                                    size=11,
                                    color=MINT_TEXT if b["status"] == "Approved" else AMBER_TEXT,
                                ),
                            ),
                        ],
                    ),
                )
            )

        return ft.Column(spacing=14, controls=[toggle, book_form, *booking_cards])

    # ==========================================
    # TAB 5: PROFILE (RESIDENT ACCOUNT)
    # ==========================================
    def build_profile_tab():
        return ft.Column(
            spacing=14,
            controls=[
                ft.Container(
                    bgcolor=WHITE,
                    padding=18,
                    border_radius=14,
                    border=box_border(BORDER, 1),
                    content=ft.Column(
                        spacing=8,
                        controls=[
                            ft.Text(resident_name, size=20, weight=ft.FontWeight.BOLD, color=NAVY),
                            ft.Text(f"Flat {flat_no} • Registered Owner • Active", size=13, color=EMERALD, weight=ft.FontWeight.W_600),
                            ft.Divider(height=12, color=BORDER),
                            ft.Text(f"Society: {society}", size=13, color=TEXT_MUTED),
                            ft.Text("Mobile: +91 98230 11002", size=13, color=TEXT_MUTED),
                            ft.Text("Financial Year: FY 2026-27", size=13, color=TEXT_MUTED),
                        ],
                    ),
                ),
                ft.ElevatedButton(
                    content=ft.Text("Sign Out", size=15, weight=ft.FontWeight.BOLD, color=WHITE),
                    bgcolor="#B91C1C",
                    width=400,
                    height=50,
                    style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=12)),
                    on_click=lambda e: on_logout(),
                ),
            ],
        )

    # ==========================================
    # MAIN RENDER LOOP (TOP BAR + 5 BOTTOM TABS)
    # ==========================================
    def refresh():
        page.clean()
        due = outstanding_amount()
        initials = "".join([p[0] for p in resident_name.split()[:2]]).upper() or "AK"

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
                            ft.Container(
                                bgcolor=MINT_BG,
                                padding=ft.Padding(10, 5, 10, 5),
                                border_radius=20,
                                on_click=lambda e: (state.update({"tab": "Pay Dues", "dues_subtab": "Pay"}), refresh()),
                                content=ft.Text(
                                    f"Pay ₹{due:,}" if due > 0 else "Dues Paid",
                                    size=11,
                                    weight=ft.FontWeight.BOLD,
                                    color=MINT_TEXT,
                                ),
                            ),
                            ft.Container(
                                width=36,
                                height=36,
                                bgcolor=NAVY,
                                border_radius=18,
                                alignment=ft.Alignment(0, 0),
                                on_click=lambda e: (state.update({"tab": "Profile"}), refresh()),
                                content=ft.Text(initials, size=12, weight=ft.FontWeight.BOLD, color=WHITE),
                            ),
                        ],
                    ),
                ],
            ),
        )

        tab_map = {
            "Home": build_home_tab,
            "Pay Dues": build_pay_dues_tab,
            "Guests": build_guests_tab,
            "Society": build_society_tab,
            "Profile": build_profile_tab,
        }

        body_scroll = ft.Container(
            expand=True,
            padding=16,
            content=ft.Column(scroll=ft.ScrollMode.AUTO, controls=[tab_map[state["tab"]]()]),
        )

        nav_items = [
            ("Home", "home"),
            ("Pay Dues", "account_balance_wallet"),
            ("Guests", "qr_code"),
            ("Society", "how_to_vote"),
            ("Profile", "person"),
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