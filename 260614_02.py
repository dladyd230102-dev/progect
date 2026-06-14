import os
import webbrowser

# 상세페이지 HTML 코드
html_content = """<!DOCTYPE html>
<html lang="ko">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>안전제일 플러그 가드 - 화재 예방 스마트 안전 커버</title>
    <style>
        :root {
            --primary-color: #FF5A5F;
            --secondary-color: #00A699;
            --bg-light: #F7F7F7;
            --text-dark: #333333;
        }
        body {
            font-family: 'Pretendard', -apple-system, sans-serif;
            margin: 0;
            padding: 0;
            background-color: #e9ecef;
            color: var(--text-dark);
            line-height: 1.6;
        }
        .container {
            max-width: 480px;
            margin: 0 auto;
            background-color: #ffffff;
            box-shadow: 0 0 20px rgba(0,0,0,0.1);
        }
        section {
            padding: 40px 20px;
        }
        h1, h2, h3 {
            margin-top: 0;
            word-break: keep-all;
        }
        .text-center { text-align: center; }
        .text-highlight { color: var(--primary-color); font-weight: bold; }
        
        .demo-img {
            width: 100%;
            height: auto;
            border-radius: 8px;
            margin: 20px 0;
            box-shadow: 0 4px 6px rgba(0,0,0,0.1);
        }

        .hook-section {
            background-color: #1a1a1a;
            color: white;
        }
        .hook-section h1 {
            font-size: 28px;
            line-height: 1.4;
        }
        .hook-section .sub-text {
            color: #ffcccc;
            font-size: 18
