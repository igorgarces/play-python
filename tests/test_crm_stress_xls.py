import time
from playwright.sync_api import Page, expect


def test_crm_stress_download_xls(page: Page):
    CICLOS = 2  # aumente gradualmente: 5, 10, 20...

    # 1. Login
    page.goto("https://homologacaoqa.g4flex.com.br:9090/", wait_until="networkidle")

    page.get_by_role("textbox", name="Login de acesso").click()
    page.get_by_role("textbox", name="Login de acesso").fill("claudio.igor")

    page.get_by_role("textbox", name="Senha").click()
    page.get_by_role("textbox", name="Senha").fill("cldgor123")

    page.get_by_role("button", name="Entrar").click()

    # Validação login
    expect(page.locator("a", has_text="Claudio Igor")).to_be_visible(timeout=15000)

    # 2. Dashboard inicial
    page.locator("div").filter(
        has_text="Dashboards IN Inicial CC"
    ).nth(4).click()

    # 3. CRM > ACT Contas
    page.get_by_role("link", name=" CRM ").click()
    page.get_by_role("link", name="ACT Contas").click()

    page.wait_for_load_state("networkidle")

    # 4. Loop de estresse (download XLS)
    for ciclo in range(1, CICLOS + 1):
        print(f" Iniciando ciclo {ciclo} – Download XLS")

        page.wait_for_timeout(1000)

        # Download XLS (Excel)
        with page.expect_download(timeout=30000) as download_info:
            page.get_by_role("button", name="xlsx").click()

        download = download_info.value
        print(f" XLS baixado: {download.suggested_filename}")

        # Pausa controlada para não saturar tudo de uma vez
        time.sleep(1)

    # 5. Logout
    page.locator("a").filter(has_text="Claudio Igor").click()
    page.get_by_role("menuitem", name=" Sair").click()

    expect(page.get_by_role("button", name="Entrar")).to_be_visible()

    print(" Teste de estresse XLS finalizado com sucesso")
