from datetime import datetime
import flet as ft

NAVY = "#0F172A"
EMERALD = "#065F46"
MINT_BG = "#DCFCE7"
MINT_TEXT = "#166534"
AMBER_BG = "#FEF3C7"
AMBER_TEXT = "#92400E"
GRAY_BG = "#F1F5F9"
CANVAS = "#F8FAFC"
WHITE = "#FFFFFF"
BORDER = "#E2E8F0"
TEXT_MUTED = "#475569"


def box_border(color: str, width: float = 1):
    side = ft.BorderSide(width, color)
    return ft.Border(top=side, bottom=side, left=side, right=side)


def status_badge(status: str):
    if status in ["Pre-Approved", "Inside Campus"]:
        bg, fg = MINT_BG, MINT_TEXT
    elif status == "Pending Approval":
        bg, fg = AMBER_BG, AMBER_TEXT
    else:
        bg, fg = GRAY_BG, TEXT_MUTED

    return ft.Container(
        bgcolor=bg,
        padding=ft.Padding(10, 4, 10, 4),
        border_radius=20,
        content=ft.Text(status, size=11, weight=ft.FontWeight.BOLD, color=fg),
    )


def render_guard_app(page: ft.Page, guard_name: str, society: str, on_logout):
    page.clean()
    page.bgcolor = CANVAS
    page.scroll = None

    state = {
        "tab": "Gate",
        "queue_subtab": "Inside",
        "entry_category": "Delivery",
        "reg_filter": "All",
        "reg_search": "",
        "pin_value": "",
        "visitors": [
            {
                "id": 1,
                "flat": "A-102",
                "name": "Rohan Mehta",
                "category": "GUEST",
                "details": "PIN: 4829",
                "pin": "4829",
                "status": "Pre-Approved",
                "in_time": "—",
                "out_time": "—",
            },
            {
                "id": 2,
                "flat": "B-204",
                "name": "Imran Shaikh",
                "category": "SERVICE",
                "details": "Bharat Company AC Technician",
                "pin": "",
                "status": "Inside Campus",
                "in_time": "12:05 PM",
                "out_time": "—",
            },
            {
                "id": 3,
                "flat": "C-301",
                "name": "Santosh Kumar",
                "category": "DELIVERY",
                "details": "Amazon",
                "pin": "",
                "status": "Checked Out",
                "in_time": "06:42 PM",
                "out_time": "06:55 PM",
            },
            {
                "id": 4,
                "flat": "A-105",
                "name": "Pratik Pawar",
                "category": "CAB",
                "details": "Uber • MH 12 RT 5621",
                "pin": "",
                "status": "Checked Out",
                "in_time": "09:12 AM",
                "out_time": "09:47 AM",
            },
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

    def now_str():
        return datetime.now().strftime("%I:%M %p")

    def inside_list():
        return [v for v in state["visitors"] if v["status"] == "Inside Campus"]

    def pending_list():
        return [v for v in state["visitors"] if v["status"] == "Pending Approval"]

    def expected_list():
        return [v for v in state["visitors"] if v["status"] == "Pre-Approved"]

    def do_checkout(visitor_id: int):
        for v in state["visitors"]:
            if v["id"] == visitor_id:
                v["status"] = "Checked Out"
                v["out_time"] = now_str()
                toast(f"{v['name']} Checked Out at {v['out_time']}")
                break
        refresh()

    def do_approve_pending(visitor_id: int):
        for v in state["visitors"]:
            if v["id"] == visitor_id:
                v["status"] = "Inside Campus"
                v["in_time"] = now_str()
                toast(f"{v['name']} Allowed In!")
                break
        refresh()

    def open_guard_profile(e):
        initials = "".join([p[0] for p in guard_name.split()[:2]]).upper() or "MB"
        dlg = ft.AlertDialog(
            title=ft.Text("Security Guard Profile", weight=ft.FontWeight.BOLD, color=NAVY),
            content=ft.Column(
                tight=True,
                spacing=8,
                controls=[
                    ft.Text(f"Guard: {guard_name} ({initials})", size=14, weight=ft.FontWeight.W_600, color=NAVY),
                    ft.Text("Gate: Main Entrance Gate • ID: GUARD-04", size=13, color=TEXT_MUTED),
                    ft.Text(f"Society: {society}", size=13, color=TEXT_MUTED),
                ],
            ),
            actions=[
                ft.TextButton("Close", on_click=lambda ev: (setattr(dlg, "open", False), page.update())),
                ft.ElevatedButton(
                    "Sign Out",
                    bgcolor="#B91C1C",
                    color=WHITE,
                    on_click=lambda ev: (setattr(dlg, "open", False), on_logout()),
                ),
            ],
        )
        page.overlay.append(dlg)
        dlg.open = True
        page.update()

    # ==========================================
    # TAB 1: GATE (4-DIGIT PASSCODE VERIFIER)
    # ==========================================
    def build_gate_tab():
        pin_boxes = []
        for idx in range(4):
            ch = state["pin_value"][idx] if idx < len(state["pin_value"]) else ""
            pin_boxes.append(
                ft.Container(
                    width=58,
                    height=60,
                    bgcolor=CANVAS,
                    border_radius=12,
                    border=box_border(NAVY if ch else BORDER, 1.5),
                    alignment=ft.Alignment(0, 0),
                    content=ft.Text(ch if ch else "•", size=24, weight=ft.FontWeight.BOLD, color=NAVY if ch else "#94A3B8"),
                )
            )

        def on_pin_change(e):
            digits = "".join([c for c in (e.control.value or "") if c.isdigit()])[:4]
            e.control.value = digits
            state["pin_value"] = digits
            for i in range(4):
                c = digits[i] if i < len(digits) else ""
                pin_boxes[i].content.value = c if c else "•"
                pin_boxes[i].content.color = NAVY if c else "#94A3B8"
                pin_boxes[i].border = box_border(NAVY if c else BORDER, 1.5)
            page.update()

        txt_pin = ft.TextField(
            value=state["pin_value"],
            hint_text="Type 4-digit PIN (e.g. 4829)",
            max_length=4,
            keyboard_type=ft.KeyboardType.NUMBER,
            text_align=ft.TextAlign.CENTER,
            border_radius=10,
            border_color=BORDER,
            bgcolor=WHITE,
            text_size=15,
            on_change=on_pin_change,
        )

        def verify_pin(e):
            entered = state["pin_value"].strip()
            if len(entered) != 4:
                toast("Enter a valid 4-digit passcode!", is_error=True)
                return
            for v in state["visitors"]:
                if v["status"] == "Pre-Approved" and v.get("pin") == entered:
                    v["status"] = "Inside Campus"
                    v["in_time"] = now_str()
                    state["pin_value"] = ""
                    toast(f"Verified! {v['name']} (Flat {v['flat']}) Allowed In.")
                    refresh()
                    return
            toast(f"Invalid or expired PIN: {entered}", is_error=True)

        expected = expected_list()
        expected_controls = []
        if expected:
            for g in expected:
                def fill_pin(ev, code=g["pin"]):
                    state["pin_value"] = code
                    refresh()

                expected_controls.append(
                    ft.Container(
                        bgcolor=MINT_BG,
                        padding=ft.Padding(12, 10, 12, 10),
                        border_radius=10,
                        on_click=fill_pin,
                        content=ft.Row(
                            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                            controls=[
                                ft.Text(f"{g['name']} • Flat {g['flat']}", size=13, weight=ft.FontWeight.W_600, color=NAVY),
                                ft.Container(
                                    bgcolor=WHITE,
                                    padding=ft.Padding(8, 3, 8, 3),
                                    border_radius=12,
                                    content=ft.Text(f"PIN: {g['pin']}", size=11, weight=ft.FontWeight.BOLD, color=MINT_TEXT),
                                ),
                            ],
                        ),
                    )
                )
        else:
            expected_controls.append(ft.Text("No pre-approved guests waiting.", size=12, color=TEXT_MUTED))

        verifier_card = ft.Container(
            bgcolor=WHITE,
            padding=16,
            border_radius=14,
            border=box_border(BORDER, 1),
            content=ft.Column(
                spacing=12,
                controls=[
                    ft.Column(
                        spacing=2,
                        controls=[
                            ft.Text("4-Digit Passcode Verifier", size=17, weight=ft.FontWeight.BOLD, color=NAVY),
                            ft.Text("Pre-approved guests & delivery PIN check", size=12, color=TEXT_MUTED),
                        ],
                    ),
                    ft.Row(alignment=ft.MainAxisAlignment.SPACE_BETWEEN, controls=pin_boxes),
                    txt_pin,
                    ft.ElevatedButton(
                        content=ft.Text("Verify Passcode & Allow In", size=14, weight=ft.FontWeight.BOLD, color=WHITE),
                        bgcolor=EMERALD,
                        width=400,
                        height=48,
                        style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=12)),
                        on_click=verify_pin,
                    ),
                    ft.Divider(height=8, color=BORDER),
                    ft.Text(f"Expected Pre-Approved Guests ({len(expected)}) — Tap to Auto-Fill", size=12, color=TEXT_MUTED),
                    *expected_controls,
                ],
            ),
        )

        ins = inside_list()
        queue_rows = []
        for v in ins[:3]:
            queue_rows.append(
                ft.Row(
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                    controls=[
                        ft.Column(
                            spacing=2,
                            controls=[
                                ft.Text(f"{v['name']} • Flat {v['flat']}", size=14, weight=ft.FontWeight.W_600, color=NAVY),
                                ft.Text(f"In: {v['in_time']}", size=12, color=TEXT_MUTED),
                            ],
                        ),
                        ft.ElevatedButton(
                            content=ft.Text("Check Out", size=12, weight=ft.FontWeight.BOLD, color=WHITE),
                            bgcolor=NAVY,
                            height=36,
                            style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=10)),
                            on_click=lambda e, vid=v["id"]: do_checkout(vid),
                        ),
                    ],
                )
            )
        if not queue_rows:
            queue_rows.append(ft.Text("No visitors currently inside campus.", size=13, color=TEXT_MUTED))

        active_queue_card = ft.Container(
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
                            ft.Text(f"Active Gate Queue ({len(ins)})", size=16, weight=ft.FontWeight.BOLD, color=NAVY),
                            ft.TextButton(
                                "Full Queue >",
                                on_click=lambda e: (state.update({"tab": "Queue"}), refresh()),
                            ),
                        ],
                    ),
                    *queue_rows,
                ],
            ),
        )

        return ft.Column(spacing=14, controls=[verifier_card, active_queue_card])

    # ==========================================
    # TAB 2: NEW ENTRY (LOG NEW GATE ENTRY)
    # ==========================================
    def build_new_entry_tab():
        categories = [
            ("Guest", "person"),
            ("Delivery", "local_shipping"),
            ("Cab / Auto", "directions_car"),
            ("Service Staff", "build"),
        ]
        cat_cards = []
        for cname, icon_name in categories:
            is_sel = state["entry_category"] == cname
            cat_cards.append(
                ft.Container(
                    expand=True,
                    height=74,
                    bgcolor=GRAY_BG if is_sel else WHITE,
                    border_radius=12,
                    border=box_border(NAVY if is_sel else BORDER, 2 if is_sel else 1),
                    alignment=ft.Alignment(0, 0),
                    on_click=lambda e, c=cname: (state.update({"entry_category": c}), refresh()),
                    content=ft.Column(
                        alignment=ft.MainAxisAlignment.CENTER,
                        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                        spacing=4,
                        controls=[
                            ft.Icon(name=icon_name, size=22, color=NAVY if is_sel else TEXT_MUTED),
                            ft.Text(cname, size=11, weight=ft.FontWeight.BOLD if is_sel else ft.FontWeight.W_500, color=NAVY),
                        ],
                    ),
                )
            )

        tf_flat = ft.TextField(hint_text="e.g. A-102", border_radius=10, border_color=BORDER, bgcolor=WHITE, text_size=14)
        tf_name = ft.TextField(hint_text="e.g. Ramesh Pawar", border_radius=10, border_color=BORDER, bgcolor=WHITE, text_size=14)
        tf_mobile = ft.TextField(
            hint_text="10-digit mobile",
            keyboard_type=ft.KeyboardType.PHONE,
            border_radius=10,
            border_color=BORDER,
            bgcolor=WHITE,
            text_size=14,
        )
        tf_company = ft.TextField(
            hint_text="Swiggy / MH 12 AB 9821",
            border_radius=10,
            border_color=BORDER,
            bgcolor=WHITE,
            text_size=14,
        )

        def submit_entry(direct: bool):
            flat = (tf_flat.value or "").strip().upper()
            name = (tf_name.value or "").strip()
            comp = (tf_company.value or "").strip() or state["entry_category"]
            if not flat or not name:
                toast("Flat Number ane Visitor Name jaruri chhe!", is_error=True)
                return

            new_rec = {
                "id": len(state["visitors"]) + 10,
                "flat": flat,
                "name": name,
                "category": state["entry_category"].upper().split()[0],
                "details": comp,
                "pin": "",
                "status": "Inside Campus" if direct else "Pending Approval",
                "in_time": now_str() if direct else "—",
                "out_time": "—",
            }
            state["visitors"].insert(0, new_rec)
            if direct:
                toast(f"Direct Entry: {name} added to Flat {flat}")
                state["tab"] = "Gate"
            else:
                toast(f"Approval Request sent to Flat {flat}")
                state["tab"] = "Queue"
                state["queue_subtab"] = "Pending"
            refresh()

        return ft.Container(
            bgcolor=WHITE,
            padding=16,
            border_radius=14,
            border=box_border(BORDER, 1),
            content=ft.Column(
                spacing=12,
                controls=[
                    ft.Column(
                        spacing=2,
                        controls=[
                            ft.Text("Log New Gate Entry", size=18, weight=ft.FontWeight.BOLD, color=NAVY),
                            ft.Text("Select category & fill visitor details", size=12, color=TEXT_MUTED),
                        ],
                    ),
                    ft.Text("Visitor Category", size=13, weight=ft.FontWeight.BOLD, color=NAVY),
                    ft.Row(spacing=8, controls=cat_cards),
                    ft.Text("Flat Number", size=13, weight=ft.FontWeight.BOLD, color=NAVY),
                    tf_flat,
                    ft.Text("Visitor Full Name", size=13, weight=ft.FontWeight.BOLD, color=NAVY),
                    tf_name,
                    ft.Text("Mobile Number", size=13, weight=ft.FontWeight.BOLD, color=NAVY),
                    tf_mobile,
                    ft.Text("Company / Vehicle No.", size=13, weight=ft.FontWeight.BOLD, color=NAVY),
                    tf_company,
                    ft.Container(height=4),
                    ft.Row(
                        spacing=10,
                        controls=[
                            ft.OutlinedButton(
                                content=ft.Text("Ask Approval", size=13, weight=ft.FontWeight.BOLD, color=NAVY),
                                expand=True,
                                height=48,
                                style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=12)),
                                on_click=lambda e: submit_entry(False),
                            ),
                            ft.ElevatedButton(
                                content=ft.Text("Direct Entry", size=13, weight=ft.FontWeight.BOLD, color=WHITE),
                                bgcolor=NAVY,
                                expand=True,
                                height=48,
                                style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=12)),
                                on_click=lambda e: submit_entry(True),
                            ),
                        ],
                    ),
                ],
            ),
        )

    # ==========================================
    # TAB 3: QUEUE (PENDING APPROVAL & INSIDE)
    # ==========================================
    def build_queue_tab():
        pend = pending_list()
        ins = inside_list()
        is_inside = state["queue_subtab"] == "Inside"

        toggle_bar = ft.Container(
            bgcolor=GRAY_BG,
            padding=4,
            border_radius=24,
            content=ft.Row(
                spacing=4,
                controls=[
                    ft.Container(
                        expand=True,
                        height=38,
                        bgcolor=NAVY if not is_inside else "transparent",
                        border_radius=20,
                        alignment=ft.Alignment(0, 0),
                        on_click=lambda e: (state.update({"queue_subtab": "Pending"}), refresh()),
                        content=ft.Text(
                            f"Pending Approval ({len(pend)})",
                            size=12,
                            weight=ft.FontWeight.BOLD,
                            color=WHITE if not is_inside else TEXT_MUTED,
                        ),
                    ),
                    ft.Container(
                        expand=True,
                        height=38,
                        bgcolor=NAVY if is_inside else "transparent",
                        border_radius=20,
                        alignment=ft.Alignment(0, 0),
                        on_click=lambda e: (state.update({"queue_subtab": "Inside"}), refresh()),
                        content=ft.Text(
                            f"Inside ({len(ins)})",
                            size=12,
                            weight=ft.FontWeight.BOLD,
                            color=WHITE if is_inside else TEXT_MUTED,
                        ),
                    ),
                ],
            ),
        )

        active_items = ins if is_inside else pend
        cards = []
        for v in active_items:
            action_btn = (
                ft.ElevatedButton(
                    content=ft.Text("Check Out", size=12, weight=ft.FontWeight.BOLD, color=WHITE),
                    bgcolor=NAVY,
                    height=36,
                    style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=10)),
                    on_click=lambda e, vid=v["id"]: do_checkout(vid),
                )
                if is_inside
                else ft.ElevatedButton(
                    content=ft.Text("Allow In", size=12, weight=ft.FontWeight.BOLD, color=WHITE),
                    bgcolor=EMERALD,
                    height=36,
                    style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=10)),
                    on_click=lambda e, vid=v["id"]: do_approve_pending(vid),
                )
            )

            cards.append(
                ft.Container(
                    bgcolor=WHITE,
                    padding=16,
                    border_radius=14,
                    border=box_border(BORDER, 1),
                    content=ft.Column(
                        spacing=8,
                        controls=[
                            ft.Row(
                                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                                controls=[
                                    ft.Text(v["name"], size=16, weight=ft.FontWeight.BOLD, color=NAVY),
                                    status_badge(v["status"]),
                                ],
                            ),
                            ft.Text(f"Flat {v['flat']} • {v['category']} • {v['details']}", size=13, color=TEXT_MUTED),
                            ft.Row(
                                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                                controls=[
                                    ft.Text(
                                        f"Entered {v['in_time']}" if is_inside else "Awaiting Resident Response",
                                        size=12,
                                        color=TEXT_MUTED,
                                    ),
                                    action_btn,
                                ],
                            ),
                        ],
                    ),
                )
            )

        if not cards:
            cards.append(
                ft.Container(
                    bgcolor=WHITE,
                    padding=24,
                    border_radius=14,
                    border=box_border(BORDER, 1),
                    alignment=ft.Alignment(0, 0),
                    content=ft.Text(
                        "No visitors currently inside campus." if is_inside else "No visitors awaiting resident approval.",
                        size=13,
                        color=TEXT_MUTED,
                    ),
                )
            )

        return ft.Column(
            spacing=14,
            controls=[
                ft.Text("Active Queue", size=20, weight=ft.FontWeight.BOLD, color=NAVY),
                toggle_bar,
                *cards,
            ],
        )

    # ==========================================
    # TAB 4: REGISTER (GATE VISITOR REGISTER)
    # ==========================================
    def build_register_tab():
        q = state["reg_search"].lower().strip()
        flt = state["reg_filter"]

        filtered = []
        for v in state["visitors"]:
            if flt == "Pre-Approved" and v["status"] != "Pre-Approved":
                continue
            if flt == "Inside" and v["status"] != "Inside Campus":
                continue
            if flt == "Out" and v["status"] != "Checked Out":
                continue
            if q and (q not in v["name"].lower() and q not in v["flat"].lower() and q not in v.get("pin", "")):
                continue
            filtered.append(v)

        chips = []
        for label in ["All", "Pre-Approved", "Inside", "Out"]:
            active = flt == label
            chips.append(
                ft.Container(
                    bgcolor=NAVY if active else WHITE,
                    padding=ft.Padding(12, 7, 12, 7),
                    border_radius=20,
                    border=box_border(NAVY if active else BORDER, 1),
                    on_click=lambda e, l=label: (state.update({"reg_filter": l}), refresh()),
                    content=ft.Text(
                        f"All ({len(state['visitors'])})" if label == "All" else label,
                        size=12,
                        weight=ft.FontWeight.W_600,
                        color=WHITE if active else NAVY,
                    ),
                )
            )

        cards = []
        for v in filtered:
            cards.append(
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
                                    ft.Text(f"{v['flat']} • {v['name']}", size=15, weight=ft.FontWeight.BOLD, color=NAVY),
                                    status_badge(v["status"]),
                                ],
                            ),
                            ft.Text(f"{v['category']} • {v['details']}", size=12, color=TEXT_MUTED),
                            ft.Text(f"In: {v['in_time']}    Out: {v['out_time']}", size=12, color=NAVY),
                        ],
                    ),
                )
            )

        return ft.Column(
            spacing=12,
            controls=[
                ft.Text(f"Gate Visitor Register ({len(state['visitors'])})", size=20, weight=ft.FontWeight.BOLD, color=NAVY),
                ft.TextField(
                    value=state["reg_search"],
                    hint_text="Search Flat, Name, or PIN...",
                    prefix_icon="search",
                    border_radius=12,
                    border_color=BORDER,
                    bgcolor=WHITE,
                    text_size=14,
                    on_change=lambda e: (state.update({"reg_search": e.control.value or ""}), refresh()),
                ),
                ft.Row(spacing=6, scroll=ft.ScrollMode.AUTO, controls=chips),
                *cards,
            ],
        )

    # ==========================================
    # MAIN RENDER LOOP (STICKY TOP & BOTTOM BAR)
    # ==========================================
    def refresh():
        page.clean()
        ins_count = len(inside_list())
        queue_count = ins_count + len(pending_list())
        initials = "".join([p[0] for p in guard_name.split()[:2]]).upper() or "MB"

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
                                on_click=lambda e: (state.update({"tab": "Queue", "queue_subtab": "Inside"}), refresh()),
                                content=ft.Text(f"Inside: {ins_count}", size=12, weight=ft.FontWeight.BOLD, color=MINT_TEXT),
                            ),
                            ft.Container(
                                width=36,
                                height=36,
                                bgcolor=NAVY,
                                border_radius=18,
                                alignment=ft.Alignment(0, 0),
                                on_click=open_guard_profile,
                                content=ft.Text(initials, size=12, weight=ft.FontWeight.BOLD, color=WHITE),
                            ),
                        ],
                    ),
                ],
            ),
        )

        tab_map = {
            "Gate": build_gate_tab,
            "New Entry": build_new_entry_tab,
            "Queue": build_queue_tab,
            "Register": build_register_tab,
        }
        body_scroll = ft.Container(
            expand=True,
            padding=16,
            content=ft.Column(scroll=ft.ScrollMode.AUTO, controls=[tab_map[state["tab"]]()]),
        )

        nav_items = [
            ("Gate", "Gate", "door_front"),
            ("New Entry", "New Entry", "add_circle_outline"),
            ("Queue", f"Queue ({queue_count})", "list_alt"),
            ("Register", "Register", "fact_check"),
        ]
        nav_controls = []
        for key, label, icon_name in nav_items:
            active = state["tab"] == key
            nav_controls.append(
                ft.Container(
                    expand=True,
                    padding=ft.Padding(0, 8, 0, 8),
                    on_click=lambda e, k=key: (state.update({"tab": k}), refresh()),
                    content=ft.Column(
                        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                        spacing=3,
                        controls=[
                            ft.Icon(name=icon_name, size=22, color=NAVY if active else TEXT_MUTED),
                            ft.Text(
                                label,
                                size=11,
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