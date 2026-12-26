class TestWhatsappLink:
    def test_whatsapp_link_exists(self):
        self.home_page.open()
        assert self.home_page.is_whatsapp_link_visible()
        assert "wa.me" in self.home_page.get_whatsapp_href()

    def test_whatsapp_link_opens(self):
        self.home_page.open()
        popup = self.home_page.click_whatsapp()
        assert "wa.me" in popup.url or "whatsapp" in popup.url
        popup.close()