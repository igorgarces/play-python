from playwright.sync_api import sync_playwright

def test_login():
    with sync_playwright() as p:
        # Abrir o navegador
        browser = p.chromium.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()
        headless = False

        # Acessar o site
        page.goto("https://homologacaoqa.g4flex.com.br:9090/")

        # Validar título da página
        assert "Example Domain" in page.title()

        # Fechar o navegador
        browser.close()
