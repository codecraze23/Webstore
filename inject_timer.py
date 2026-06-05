import re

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

with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

# Replace the first instance of </body> starting from the bottom
if '</body>' in html:
    html = html.replace('</body>', script_to_inject + '\n</body>', 1)
else:
    # If no </body>, just append it
    html += script_to_inject

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html)

print('Timer script injected successfully.')
