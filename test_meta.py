from playwright.sync_api import sync_playwright

URL = (
    "https://www.facebook.com/ads/library/"
    "?active_status=active"
    "&ad_type=all"
    "&country=KR"
)

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)

    page = browser.new_page(
        viewport={"width": 1440, "height": 1000},
        locale="ko-KR"
    )

    print("Meta Ad Library 접속 시작")
    print("URL:", URL)

    response = page.goto(
        URL,
        wait_until="domcontentloaded",
        timeout=60000
    )

    print("HTTP status:", response.status if response else "없음")
    print("페이지 제목:", page.title())
    print("현재 URL:", page.url)

    page.wait_for_timeout(10000)

    body_text = page.locator("body").inner_text()

    print("본문 길이:", len(body_text))
    print("광고 라이브러리 문구:", "광고 라이브러리" in body_text)
    print("로그인 문구:", "로그인" in body_text)
    print("보안 확인 문구:", "보안 확인" in body_text)

    # 실제 화면 확인용
    page.screenshot(path="meta_library_test.png", full_page=True)

    # 응답 HTML도 일부 저장
    html = page.content()
    with open("meta_library_test.html", "w", encoding="utf-8") as f:
        f.write(html)

    print("스크린샷/HTML 저장 완료")

    browser.close()
