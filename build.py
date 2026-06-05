import re

with open('index_nocache.html', 'r', encoding='utf-8') as f:
    html = f.read()

# Replace root-relative hrefs/srcs with absolute ones
html = html.replace('href="/', 'href="https://store.blizmatt.com/')
html = html.replace('src="/', 'src="https://store.blizmatt.com/')

# Ensure we remove the <base> tag if it existed in previous iterations
# But index_nocache.html is fresh, so it doesn't have it.

script_to_inject = """
<script>
    document.addEventListener("DOMContentLoaded", function() {
        const wrappers = document.querySelectorAll('.elementor-countdown-wrapper');
        wrappers.forEach(wrapper => {
            const clone = wrapper.cloneNode(true);
            wrapper.parentNode.replaceChild(clone, wrapper);
            
            let minutesSpan = clone.querySelector('.elementor-countdown-minutes');
            let secondsSpan = clone.querySelector('.elementor-countdown-seconds');
            
            if (minutesSpan && secondsSpan) {
                let totalSeconds = 10 * 60; // 10 minutes
                
                function updateTimer() {
                    let m = Math.floor(totalSeconds / 60);
                    let s = totalSeconds % 60;
                    minutesSpan.innerHTML = m < 10 ? '0' + m : m;
                    secondsSpan.innerHTML = s < 10 ? '0' + s : s;
                    if (totalSeconds > 0) {
                        totalSeconds--;
                    }
                }
                
                updateTimer();
                setInterval(updateTimer, 1000);
            }
        });
    });
</script>
"""

if '</body>' in html:
    html = html.replace('</body>', script_to_inject + '\n</body>', 1)
else:
    html += script_to_inject

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html)

print("index.html created successfully with uncached code and timer injected.")
