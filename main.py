import flet as ft
from resident_panel import render_resident_app
from admin_panel import render_admin_app
from super_admin_panel import render_super_admin_app
from guard_panel import render_guard_app

# PARISAR Brand Color Palette
NAVY = "#0F172A"
EMERALD = "#065F46"
MINT_BG = "#DCFCE7"
MINT_TEXT = "#166534"
CANVAS = "#F8FAFC"
WHITE = "#FFFFFF"
BORDER = "#E2E8F0"
TEXT_MUTED = "#475569"


def box_border(color: str, width: float = 1):
    side = ft.BorderSide(width, color)
    return ft.Border(top=side, bottom=side, left=side, right=side)


def main(page: ft.Page):
    page.title = "PARISAR® — Housing Society ERP & Smart Gate"
    page.bgcolor = NAVY
    page.padding = 0
    page.scroll = ft.ScrollMode.AUTO

    try:
        page.window.width = 400
        page.window.height = 820
    except Exception:
        pass

    selected_role = {"value": "Resident"}

    def show_toast(msg: str, is_error: bool = False):
        sb = ft.SnackBar(
            content=ft.Text(msg, color=WHITE, weight=ft.FontWeight.W_500),
            bgcolor="#B91C1C" if is_error else EMERALD,
        )
        page.overlay.append(sb)
        sb.open = True
        page.update()

    # ==========================================
    # SCREEN 3: ROLE ROUTER
    # ==========================================
    def show_role_home(role: str, user_name: str, society: str):
        if role == "Resident":
            render_resident_app(page, "Aarav Kulkarni", "A-102", society, show_login)
            return
        if role == "Committee Admin":
            render_admin_app(page, "Rajeshwar Deshmukh", "A-101", society, show_login)
            return
        if role == "Super Admin":
            render_super_admin_app(page, "founder@globaldsio.in", "GLOBALDSIO IT SOLUTION", show_login)
            return
        if role == "Gate Guard":
            render_guard_app(page, user_name.replace(" (Main Gate)", ""), society, show_login)
            return

        page.clean()
        page.bgcolor = CANVAS

        header = ft.Container(
            bgcolor=WHITE,
            padding=ft.Padding(18, 14, 18, 14),
            border=ft.Border(bottom=ft.BorderSide(1, BORDER)),
            content=ft.Row(
                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                controls=[
                    ft.Column(
                        spacing=2,
                        controls=[
                            ft.Text("PARISAR", size=20, weight=ft.FontWeight.BOLD, color=NAVY),
                            ft.Text(society, size=12, color=TEXT_MUTED),
                        ],
                    ),
                    ft.Row(
                        spacing=8,
                        controls=[
                            ft.Container(
                                bgcolor=MINT_BG,
                                padding=ft.Padding(10, 5, 10, 5),
                                border_radius=20,
                                content=ft.Text(role, size=11, weight=ft.FontWeight.BOLD, color=MINT_TEXT),
                            ),
                            ft.IconButton(
                                icon="logout",
                                icon_color=NAVY,
                                tooltip="Sign Out",
                                on_click=lambda e: show_login(),
                            ),
                        ],
                    ),
                ],
            ),
        )

        body = ft.Container(
            padding=20,
            content=ft.Container(
                bgcolor=WHITE,
                padding=20,
                border_radius=16,
                border=box_border(BORDER, 1),
                content=ft.Column(
                    spacing=10,
                    controls=[
                        ft.Text(f"Welcome, {user_name}!", size=20, weight=ft.FontWeight.BOLD, color=NAVY),
                        ft.Text(
                            f"Tame '{role}' panel ma login thay gaya cho. Have next step ma aapde aa screen banavishu.",
                            size=14,
                            color=TEXT_MUTED,
                        ),
                    ],
                ),
            ),
        )

        page.add(ft.Column(spacing=0, controls=[header, body]))
        page.update()

    # ==========================================
    # SCREEN 2: UNIFIED 4-IN-1 ROLE LOGIN PAGE
    # ==========================================
    def show_login():
        page.clean()
        page.bgcolor = CANVAS
        page.scroll = ft.ScrollMode.AUTO

        society_dropdown = ft.Dropdown(
            value="Florencia Residency CHS Ltd.",
            border_radius=10,
            border_color=BORDER,
            bgcolor=WHITE,
            text_size=14,
            options=[
                ft.dropdown.Option("Florencia Residency CHS Ltd."),
                ft.dropdown.Option("Emerald Greens Co-op Housing"),
                ft.dropdown.Option("Heritage Heights Towers CHS"),
            ],
        )

        society_box = ft.Column(
            spacing=6,
            controls=[
                ft.Text("Society", size=13, weight=ft.FontWeight.BOLD, color=NAVY),
                society_dropdown,
            ],
        )

        lbl_identifier = ft.Text("Mobile Number or Email", size=13, weight=ft.FontWeight.BOLD, color=NAVY)
        txt_identifier = ft.TextField(
            value="9823011002",
            hint_text="e.g. 9823011002",
            border_radius=10,
            border_color=BORDER,
            bgcolor=WHITE,
            text_size=14,
        )

        lbl_secret = ft.Text("Password", size=13, weight=ft.FontWeight.BOLD, color=NAVY)
        txt_secret = ft.TextField(
            value="123456",
            hint_text="Enter password",
            password=True,
            can_reveal_password=True,
            border_radius=10,
            border_color=BORDER,
            bgcolor=WHITE,
            text_size=14,
        )

        role_names = ["Resident", "Committee Admin", "Gate Guard", "Super Admin"]
        role_containers = {}

        def select_role(role: str):
            selected_role["value"] = role
            for r_name, box in role_containers.items():
                is_active = r_name == role
                box.bgcolor = NAVY if is_active else WHITE
                box.border = box_border(NAVY if is_active else BORDER, 1.5)
                box.content.color = WHITE if is_active else NAVY

            society_box.visible = role != "Super Admin"

            if role == "Gate Guard":
                lbl_identifier.value = "Guard Name / Gate ID"
                txt_identifier.value = "Mahesh Bhosale"
                lbl_secret.value = "4-Digit Guard PIN (Try: 1122)"
                txt_secret.value = "1122"
            elif role == "Super Admin":
                lbl_identifier.value = "Platform Root Email"
                txt_identifier.value = "founder@globaldsio.in"
                lbl_secret.value = "Master Password"
                txt_secret.value = "admin123"
            elif role == "Committee Admin":
                lbl_identifier.value = "Admin Mobile Number"
                txt_identifier.value = "9823011001"
                lbl_secret.value = "Password"
                txt_secret.value = "123456"
            else:
                lbl_identifier.value = "Mobile Number or Email"
                txt_identifier.value = "9823011002"
                lbl_secret.value = "Password"
                txt_secret.value = "123456"

            page.update()

        for r in role_names:
            c = ft.Container(
                expand=True,
                height=44,
                alignment=ft.Alignment(0, 0),
                border_radius=10,
                bgcolor=NAVY if r == "Resident" else WHITE,
                border=box_border(NAVY if r == "Resident" else BORDER, 1.5),
                on_click=lambda e, role=r: select_role(role),
                content=ft.Text(
                    r,
                    size=13,
                    weight=ft.FontWeight.W_600,
                    color=WHITE if r == "Resident" else NAVY,
                ),
            )
            role_containers[r] = c

        def handle_login(e):
            role = selected_role["value"]
            ident = (txt_identifier.value or "").strip()
            secret = (txt_secret.value or "").strip()
            soc = "GLOBALDSIO IT SOLUTION" if role == "Super Admin" else (society_dropdown.value or "")

            if not ident or not secret:
                show_toast("Please enter both fields!", is_error=True)
                return

            if role == "Gate Guard" and secret not in ["1122", "3344"]:
                show_toast("Invalid Guard PIN! Use 1122 or 3344.", is_error=True)
                return

            user_map = {
                "Resident": "Aarav Kulkarni (Flat A-102)",
                "Committee Admin": "Rajeshwar Deshmukh (Flat A-101)",
                "Gate Guard": f"{ident} (Main Gate)",
                "Super Admin": "GLOBALDSIO Platform Root",
            }
            show_toast(f"Signed in as {role}")
            show_role_home(role, user_map[role], soc)

        login_card = ft.Container(
            bgcolor=WHITE,
            padding=20,
            border_radius=16,
            border=box_border(BORDER, 1),
            content=ft.Column(
                spacing=12,
                controls=[
                    ft.Text("Welcome Back", size=20, weight=ft.FontWeight.BOLD, color=NAVY),
                    ft.Text("Select your role & sign in to continue", size=13, color=TEXT_MUTED),
                    ft.Row(spacing=8, controls=[role_containers["Resident"], role_containers["Committee Admin"]]),
                    ft.Row(spacing=8, controls=[role_containers["Gate Guard"], role_containers["Super Admin"]]),
                    ft.Container(height=4),
                    society_box,
                    lbl_identifier,
                    txt_identifier,
                    lbl_secret,
                    txt_secret,
                    ft.Container(height=6),
                    ft.ElevatedButton(
                        content=ft.Text("Sign In Securely", size=15, weight=ft.FontWeight.BOLD, color=WHITE),
                        bgcolor=EMERALD,
                        width=400,
                        height=50,
                        style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=12)),
                        on_click=handle_login,
                    ),
                ],
            ),
        )

        page.add(
            ft.Container(
                padding=20,
                content=ft.Column(
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                    spacing=6,
                    controls=[
                        ft.Container(height=10),
                        ft.Text("PARISAR®", size=28, weight=ft.FontWeight.BOLD, color=NAVY),
                        ft.Text("Housing Society ERP & Smart Gate", size=13, color=TEXT_MUTED),
                        ft.Container(height=12),
                        login_card,
                        ft.Container(height=12),
                        ft.Text("Powered by GLOBALDSIO IT SOLUTION", size=12, color=TEXT_MUTED),
                    ],
                ),
            )
        )
        page.update()

    # ==========================================
    # SCREEN 1: COVER PAGE / SPLASH SCREEN
    # ==========================================
    def show_splash():
        page.clean()
        page.bgcolor = NAVY
        page.scroll = ft.ScrollMode.AUTO

        def pill(text: str):
            return ft.Container(
                bgcolor="#1E293B",
                padding=ft.Padding(18, 10, 18, 10),
                border_radius=24,
                border=box_border("#334155", 1),
                content=ft.Text(f"✓  {text}", size=13, color=WHITE, weight=ft.FontWeight.W_500),
            )

        splash_view = ft.Container(
            padding=24,
            content=ft.Column(
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                spacing=12,
                controls=[
                    ft.Container(height=45),
                    ft.Container(
                        width=84,
                        height=84,
                        bgcolor=EMERALD,
                        border_radius=22,
                        alignment=ft.Alignment(0, 0),
                        content=ft.Icon(name="shield", color=WHITE, size=44),
                    ),
                    ft.Container(height=6),
                    ft.Text("PARISAR®", size=34, weight=ft.FontWeight.BOLD, color=WHITE),
                    ft.Text("Housing Society ERP & Smart Gate", size=15, color="#CBD5E1"),
                    ft.Container(height=18),
                    pill("Direct-to-Society UPI Billing"),
                    pill("4-Digit Smart Gate Passcode"),
                    pill("100% CA Audit Ready Ledgers"),
                    ft.Container(height=40),
                    ft.ElevatedButton(
                        content=ft.Row(
                            alignment=ft.MainAxisAlignment.CENTER,
                            controls=[
                                ft.Text("Get Started", size=16, weight=ft.FontWeight.BOLD, color=NAVY),
                                ft.Icon(name="arrow_forward", color=NAVY, size=20),
                            ],
                        ),
                        bgcolor=WHITE,
                        width=360,
                        height=54,
                        style=ft.ButtonStyle(shape=ft.RoundedRectangleBorder(radius=14)),
                        on_click=lambda e: show_login(),
                    ),
                    ft.Container(height=10),
                    ft.Text("Powered by GLOBALDSIO IT SOLUTION", size=12, color="#94A3B8"),
                ],
            ),
        )

        page.add(splash_view)
        page.update()

    show_splash()


if hasattr(ft, "app"):
    ft.app(main)
else:
    ft.run(main)