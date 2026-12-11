"""把畫布的 Main.dc.html 轉成 GitHub Pages 用的 index.html。

用法：python3 build.py <Main.dc.html 路徑>
Email 不以明文出現在輸出裡（反轉後由瀏覽器組回），避免爬蟲收集。
"""
import re
import sys

PHOTO_BLOB = '/_blob/08af241d0f75569a680e826a4ae9cda7'
EMAIL_RE = re.compile(r'<a href="mailto:([^@"]+)@([^"]+)"([^>]*)>[^<]*</a>')

src = open(sys.argv[1], encoding='utf-8').read()
style = re.search(r'<style>(.*?)</style>', src, re.S).group(1)
# 畫布的 .wrap 有行內 flex-direction: row，窄螢幕規則要 !important 才蓋得過
style = style.replace('.wrap{flex-direction:column}', '.wrap{flex-direction:column!important}')
body = re.search(r'</helmet>(.*?)</x-dc>', src, re.S).group(1).replace(PHOTO_BLOB, 'photo.png')

body, n = EMAIL_RE.subn(
    lambda m: f'<a class="em" data-u="{m.group(1)[::-1]}" data-d="{m.group(2)[::-1]}"{m.group(3)}>（需開啟 JavaScript 顯示）</a>',
    body)
if n == 0:
    sys.exit('找不到 Email 連結，畫布格式可能變了，請檢查')

html = f'''<!doctype html>
<html lang="zh-Hant-TW">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow, noarchive">
<title>周運倫 Allen 履歷</title>
<style>{style}</style>
</head>
<body>{body}
<script>
document.querySelectorAll('a.em').forEach(function (a) {{
  var e = a.dataset.u.split('').reverse().join('') + '@' + a.dataset.d.split('').reverse().join('');
  a.href = 'mailto:' + e;
  a.textContent = e;
}});
</script>
</body>
</html>
'''
if '@gmail.com' in html:
    sys.exit('輸出裡仍有明文 Email，停止')
open('index.html', 'w', encoding='utf-8').write(html)
print('index.html 已更新')
