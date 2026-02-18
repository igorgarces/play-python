import time
from playwright.sync_api import Page, expect


def test_crm_stress_leads_filter(page: Page):
    CICLOS = 2

    # Login
    page.goto("https://homologacaoqa.g4flex.com.br:9090/", wait_until="networkidle")

    page.get_by_role("textbox", name="Login de acesso").fill("claudio.igor")
    page.get_by_role("textbox", name="Senha").fill("cldgor123")
    page.get_by_role("button", name="Entrar").click()

    expect(page.locator("a", has_text="Claudio Igor")).to_be_visible(timeout=15000)

    # Navegação
    page.get_by_role("link", name=" CRM ").click()
    page.get_by_role("link", name="LEAD Leads").click()
    page.wait_for_load_state("networkidle")

    # Loop de estresse
    for ciclo in range(1, CICLOS + 1):
        print(f" Ciclo {ciclo} - Filtragem de Leads")

        page.wait_for_timeout(1000)

        # Campo data
        data_input = page.get_by_role("textbox").nth(4)
        data_input.click()
        data_input.fill("01/01/2026")

        #  FECHA O DATEPICKER
        data_input.press("Enter")
        page.keyboard.press("Escape")
        page.wait_for_timeout(300)

        # Filtrar
        page.get_by_role("button", name="Filtrar Leads").click()

        page.wait_for_load_state("networkidle")
        page.wait_for_timeout(1000)

        # Download XLS
        with page.expect_download(timeout=30000) as download_info:
            page.get_by_role("button", name="xlsx").click()

        download = download_info.value
        print(f" XLS Leads baixado: {download.suggested_filename}")

        time.sleep(1)

    # Logout
    page.locator("a").filter(has_text="Claudio Igor").click()
    page.get_by_role("menuitem", name=" Sair").click()

    expect(page.get_by_role("button", name="Entrar")).to_be_visible()

    print(" Teste de estresse de Leads finalizado")
