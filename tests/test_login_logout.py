from playwright.sync_api import Page, expect

def test_login_logout(page: Page):
    # 1. Acessar o sistema
    page.goto("https://homologacaoqa.g4flex.com.br:9090/")

    # 2. Login
    page.get_by_role("textbox", name="Login de acesso").click()
    page.get_by_role("textbox", name="Login de acesso").fill("claudio.igor")

    page.get_by_role("textbox", name="Senha").click()
    page.get_by_role("textbox", name="Senha").fill("cldgor123")

    page.get_by_role("button", name="Entrar").click()

    # 3. Validar que o login funcionou (nome do usuário visível)
    expect(page.locator("a", has_text="Claudio Igor")).to_be_visible()

    # 4. Abrir menu do usuário
    page.locator("a").filter(has_text="Claudio Igor").click()

    # 5. Logout
    page.get_by_role("menuitem", name=" Sair").click()

    # 6. Validar que voltou para tela de login
    expect(page.get_by_role("button", name="Entrar")).to_be_visible()
