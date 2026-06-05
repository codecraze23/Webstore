import urllib.request

url = 'https://store.blizmatt.com/liquid-codes/'
req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
try:
    with urllib.request.urlopen(req) as response:
        html = response.read().decode('utf-8')
        
    # Inject <base> tag right after <head> to fix ALL relative assets
    head_tag = '<head>'
    base_tag = '<base href="https://store.blizmatt.com/">'
    
    if head_tag in html:
        html = html.replace(head_tag, head_tag + '\n' + base_tag, 1)
    else:
        # Fallback if case differs
        html = html.replace('<head ', head_tag + '\n' + base_tag + '\n<head ')
    
    with open('index.html', 'w', encoding='utf-8') as f:
        f.write(html)
    print('HTML downloaded and base tag injected successfully.')
except Exception as e:
    print('Error:', e)
