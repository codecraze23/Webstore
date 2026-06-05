import re

with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

# Replace any relative path that points to WordPress directories
# This catches href="/wp-content...", src="/wp-content...", data-src="/wp-content...", url('/wp-content...'), etc.
html = re.sub(r'(["\'])/wp-content/', r'\1https://store.blizmatt.com/wp-content/', html)
html = re.sub(r'(["\'])/wp-includes/', r'\1https://store.blizmatt.com/wp-includes/', html)
html = re.sub(r'(["\'])/wp-json/', r'\1https://store.blizmatt.com/wp-json/', html)

# Also fix srcset which has a slightly different format (e.g. srcset="/wp-content/... 1024w, /wp-content/... 800w")
html = re.sub(r'(,\s*)/wp-content/', r'\1https://store.blizmatt.com/wp-content/', html)

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html)

print("Paths fixed successfully.")
