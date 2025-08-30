        let messageQueue = [];
        const MAX_MESSAGES = 5; // 最大同时显示消息数

        function createAlert(message, type) {
            const alert = document.createElement('div');
            alert.className = `alert ${type}`;

            const messageSpan = document.createElement('span');
            messageSpan.className = 'message';
            messageSpan.textContent = message;

            const closeBtn = document.createElement('span');
            closeBtn.className = 'close-btn';
            closeBtn.innerHTML = '&times;';
            closeBtn.onclick = () => removeAlert(alert);

            alert.appendChild(messageSpan);
            alert.appendChild(closeBtn);

            return alert;
        }

        export function showAlert(message, type = 'info') {
            const container = document.getElementById('alertContainer');
            const newAlert = createAlert(message, type);

            // 添加到队列
            messageQueue.push(newAlert);

            // 保持最大消息数
            if (messageQueue.length > MAX_MESSAGES) {
                const oldest = messageQueue.shift();
                oldest.remove();
            }

            // 添加到容器顶部
            container.insertBefore(newAlert, container.firstChild);

            // 自动关闭
            setTimeout(() => removeAlert(newAlert), 3000);
        }

        function removeAlert(alert) {
            if (!alert) return;

            alert.classList.add('fade-out');
            setTimeout(() => {
                alert.remove();
                messageQueue = messageQueue.filter(item => item !== alert);
            }, 500);
        }