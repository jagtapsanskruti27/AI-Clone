document.addEventListener("DOMContentLoaded", function () {
    console.log("AI Clone frontend loaded successfully.");

    // -------------------------------
    // Sidebar toggle
    // -------------------------------
    const sidebarToggle = document.getElementById("sidebarToggle");
    const sidebar = document.getElementById("sidebar");
    if (sidebarToggle && sidebar) {
        sidebarToggle.addEventListener("click", function () {
            sidebar.classList.toggle("show");
        });
    }

    // -------------------------------
    // Notification elements
    // -------------------------------
    const bell     = document.getElementById("notificationBell");
    const dropdown = document.getElementById("notificationDropdown");
    const list     = document.getElementById("notificationList");
    const badge    = document.getElementById("notificationBadge");
    const total    = document.getElementById("notificationTotal");

    if (!bell || !dropdown || !list) {
        console.error("Notification elements not found:", { bell, dropdown, list });
        return;
    }

    let lastUnreadCount = 0;

    // -------------------------------
    // CSRF token (needed for POST mark_as_read)
    // -------------------------------
    function getCSRFToken() {
        const match = document.cookie
            .split("; ")
            .find((row) => row.startsWith("csrftoken="));
        return match ? decodeURIComponent(match.split("=")[1]) : "";
    }

    // -------------------------------
    // Normalize API response → array
    // Supports: bare array, DRF paginated {results: [...]},
    //           custom {notifications: [...]}, or {data: [...]}
    // -------------------------------
    function normalizeNotifications(data) {
        if (Array.isArray(data))                       return data;
        if (data && Array.isArray(data.results))       return data.results;
        if (data && Array.isArray(data.notifications)) return data.notifications;
        if (data && Array.isArray(data.data))          return data.data;
        return [];
    }

    // -------------------------------
    // Render the dropdown list
    // -------------------------------
    function renderNotifications(items) {
        list.innerHTML = "";

        if (!items.length) {
            list.innerHTML =
                '<p class="notification-empty">No notifications yet.</p>';
            if (badge) { badge.textContent = "0"; badge.hidden = true; }
            if (total) { total.textContent = "0"; }
            return;
        }

        // Sort newest first (safety net if backend ordering is off)
        const sorted = items.slice().sort(
            (a, b) => new Date(b.created_at) - new Date(a.created_at)
        );

        const unreadCount = sorted.filter((n) => n.is_read === false).length;
        if (badge) {
            badge.textContent = unreadCount;
            badge.hidden = unreadCount === 0;
        }
        if (total) total.textContent = sorted.length;

        sorted.forEach(function (notification) {
            const item = document.createElement("div");
            item.className = "notification-item";
            if (notification.is_read === false) item.classList.add("unread");
            if (notification.id != null) item.dataset.id = notification.id;

            const title = document.createElement("strong");
            title.textContent = notification.title || "Notification";

            const message = document.createElement("p");
            message.textContent = notification.message || "";

            const date = document.createElement("small");
            if (notification.created_at) {
                date.textContent = new Date(
                    notification.created_at
                ).toLocaleString();
            }

            item.appendChild(title);
            item.appendChild(message);
            item.appendChild(date);

            // Mark as read when user clicks it
            item.addEventListener("click", function () {
                markAsRead(notification.id, item);
            });

            list.appendChild(item);
        });
    }

    // -------------------------------
    // Full fetch + render (slow path)
    // -------------------------------
    function loadNotifications() {
        console.log("Fetching notifications...");

        // Only show "Loading..." if list is currently empty
        if (!list.children.length) {
            list.innerHTML =
                '<p class="notification-empty">Loading notifications...</p>';
        }

        fetch("/api/notifications/", {
            method: "GET",
            credentials: "same-origin",
            headers: {
                "Accept": "application/json",
                "X-Requested-With": "XMLHttpRequest"
            }
        })
            .then(function (response) {
                console.log("Notification API status:", response.status);
                if (!response.ok) {
                    throw new Error("API error: " + response.status);
                }
                return response.json();
            })
            .then(function (data) {
                console.log("Notifications received:", data);
                renderNotifications(normalizeNotifications(data));
            })
            .catch(function (error) {
                console.error("Notification loading failed:", error);
                list.innerHTML =
                    '<p class="notification-empty">Could not load notifications. Please refresh.</p>';
            });
    }

    // -------------------------------
    // Lightweight badge-only refresh (polled every 30s)
    // -------------------------------
    function refreshBadgeOnly() {
        fetch("/api/notifications/", {
            method: "GET",
            credentials: "same-origin",
            headers: { "Accept": "application/json" }
        })
            .then(function (res) { return res.ok ? res.json() : Promise.reject(res.status); })
            .then(function (data) {
                const items = normalizeNotifications(data);
                const unread = items.filter((n) => n.is_read === false).length;
                if (badge) {
                    badge.textContent = unread;
                    badge.hidden = unread === 0;
                }

                // If dropdown is open, re-render silently with new items
                if (!dropdown.hidden) {
                    renderNotifications(items);
                }

                // New unread notification arrived?
                if (unread > lastUnreadCount) {
                    showDesktopNotification(
                        "You have " + unread + " new notification" + (unread > 1 ? "s" : "") + "."
                    );
                    playBeep();
                }
                lastUnreadCount = unread;
            })
            .catch(function (err) {
                console.error("Badge poll failed:", err);
            });
    }

    // -------------------------------
    // Mark a notification as read
    // -------------------------------
    function markAsRead(id, itemEl) {
        if (id == null) return;
        if (itemEl && !itemEl.classList.contains("unread")) return;

        fetch("/api/notifications/" + id + "/mark_as_read/", {
            method: "POST",
            credentials: "same-origin",
            headers: {
                "Content-Type": "application/json",
                "X-CSRFToken": getCSRFToken(),
                "X-Requested-With": "XMLHttpRequest"
            },
            body: "{}"
        })
            .then(function (res) {
                if (!res.ok) throw new Error("mark_as_read failed: " + res.status);
                if (itemEl) itemEl.classList.remove("unread");
                lastUnreadCount = Math.max(0, lastUnreadCount - 1);
                if (badge) {
                    badge.textContent = lastUnreadCount;
                    badge.hidden = lastUnreadCount === 0;
                }
            })
            .catch(function (err) {
                console.error("mark_as_read error:", err);
            });
    }

    // -------------------------------
    // Browser desktop notification
    // -------------------------------
    function showDesktopNotification(body) {
        if (!("Notification" in window)) return;
        if (Notification.permission === "granted") {
            try { new Notification("AI Clone", { body: body }); } catch (e) {}
        }
    }

    // -------------------------------
    // Tiny beep using WebAudio (no asset needed)
    // -------------------------------
    let audioCtx = null;
    function playBeep() {
        try {
            audioCtx = audioCtx || new (window.AudioContext || window.webkitAudioContext)();
            const osc = audioCtx.createOscillator();
            const gain = audioCtx.createGain();
            osc.connect(gain);
            gain.connect(audioCtx.destination);
            osc.frequency.value = 880;
            gain.gain.value = 0.05;
            osc.start();
            osc.stop(audioCtx.currentTime + 0.15);
        } catch (e) { /* ignore */ }
    }

    // -------------------------------
    // Bell click → toggle dropdown
    // -------------------------------
    bell.addEventListener("click", function (event) {
        event.stopPropagation();
        dropdown.hidden = !dropdown.hidden;
        bell.setAttribute("aria-expanded", String(!dropdown.hidden));
        if (!dropdown.hidden) loadNotifications();
    });

    // -------------------------------
    // Close dropdown when clicking outside
    // -------------------------------
    document.addEventListener("click", function (event) {
        if (!event.target.closest(".notification-container")) {
            dropdown.hidden = true;
            bell.setAttribute("aria-expanded", "false");
        }
    });

    // -------------------------------
    // Ask for desktop notification permission once
    // -------------------------------
    if ("Notification" in window && Notification.permission === "default") {
        Notification.requestPermission().catch(function () {});
    }

    // -------------------------------
    // INITIAL LOAD + POLLING
    // -------------------------------
    loadNotifications();                          // fixes "history not loading"
    setInterval(refreshBadgeOnly, 30000);         // fixes "can't get notified" — every 30s
});