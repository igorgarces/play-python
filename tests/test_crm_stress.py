import re
import time
from playwright.sync_api import Page, expect


def test_crm_stress(page: Page):
    CICLOS = 2  # aumente gradualmente: 5, 10, 20...

    # 1. Login
    page.goto("https://homologacaoqa.g4flex.com.br:9090/", wait_until="networkidle")

    page.get_by_role("textbox", name="Login de acesso").click()
    page.get_by_role("textbox", name="Login de acesso").fill("claudio.igor")

    page.get_by_role("textbox", name="Senha").click()
    page.get_by_role("textbox", name="Senha").fill("cldgor123")

    page.get_by_role("button", name="Entrar").click()

    # Validação de login
    expect(page.locator("a", has_text="Claudio Igor")).to_be_visible(timeout=15000)

    # 2. Acessar dashboard inicial
    page.locator("div").filter(
        has_text="Dashboards IN Inicial CC"
    ).nth(4).click()

    # 3. Navegar até CRM > ACT Contas
    page.get_by_role("link", name=" CRM ").click()
    page.get_by_role("link", name="ACT Contas").click()

    page.wait_for_load_state("networkidle")

    # 4. Loop de estresse
    for ciclo in range(1, CICLOS + 1):
        print(f" Iniciando ciclo {ciclo}")

        page.wait_for_timeout(1000)

        # Abrir filtro de data
        page.locator("div").filter(
            has_text=re.compile(r"^Buscar por data$")
        ).nth(1).click()

        page.get_by_text("Buscar por data").click()

        # Filtrar contas
        page.get_by_role("button", name="Filtrar Contas").click()
        page.wait_for_timeout(1500)

        # Download CSV
        with page.expect_download() as download_info:
            page.get_by_role("button", name="csv").click()

        download = download_info.value
        print(f" Download realizado: {download.suggested_filename}")

        # Fecha modal/filtro
        page.locator("div").filter(
            has_text="×FlexIA SquadSelecione o"
        ).nth(4).click()

        # Pausa controlada para estresse
        time.sleep(1)

    # 5. Logout
    page.locator("a").filter(has_text="Claudio Igor").click()
    page.get_by_role("menuitem", name=" Sair").click()

    # Validação logout
    expect(page.get_by_role("button", name="Entrar")).to_be_visible()

    print(" Teste de estresse CRM finalizado com sucesso")
