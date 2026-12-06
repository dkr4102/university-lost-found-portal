(function () {
    "use strict";

    const STORAGE_KEY = "ulaf_gh_pages_state_v1";
    const FLASH_KEY = "ulaf_gh_pages_flash_v1";
    const CHART_PALETTE = [
        "#0F172A",
        "#334155",
        "#475569",
        "#64748B",
        "#94A3B8",
        "#1E293B",
        "#CBD5E1",
        "#3F4D63"
    ];

    function getSeedState() {
        return {
            currentUserId: null,
            nextIds: {
                user: 6,
                found: 8,
                lost: 6,
                notification: 5
            },
            users: [
                {
                    user_id: 1,
                    name: "Rahul Verma",
                    email: "rahul@university.edu",
                    password: "student@123",
                    role: "student",
                    created_at: "2026-08-20 09:30:00"
                },
                {
                    user_id: 2,
                    name: "Lost & Found Department",
                    email: "admin@university.edu",
                    password: "admin@123",
                    role: "admin",
                    created_at: "2026-08-20 09:00:00"
                },
                {
                    user_id: 3,
                    name: "Prof. Robert Jenkins",
                    email: "rjenkins@university.edu",
                    password: "student@123",
                    role: "faculty",
                    created_at: "2026-08-20 09:45:00"
                },
                {
                    user_id: 4,
                    name: "Sarah Chen",
                    email: "schen@university.edu",
                    password: "student@123",
                    role: "student",
                    created_at: "2026-08-21 10:15:00"
                },
                {
                    user_id: 5,
                    name: "Marcus Taylor",
                    email: "mtaylor@university.edu",
                    password: "student@123",
                    role: "student",
                    created_at: "2026-08-21 11:00:00"
                }
            ],
            foundItems: [
                {
                    found_item_id: 1,
                    user_id: 1,
                    item_name: "Scientific Calculator TI-84 Plus",
                    description: "Blue casing with student name sticker on reverse",
                    found_location: "Math Block Hall 2",
                    found_date: "24-08-2026",
                    status: "AVAILABLE",
                    created_at: "2026-08-24 14:10:00"
                },
                {
                    found_item_id: 2,
                    user_id: 3,
                    item_name: "Water Bottle Hydro Flask",
                    description: "Matte black 32oz insulated stainless bottle",
                    found_location: "Sports Gymnasium",
                    found_date: "23-08-2026",
                    status: "AVAILABLE",
                    created_at: "2026-08-23 16:40:00"
                },
                {
                    found_item_id: 3,
                    user_id: 4,
                    item_name: "Silver Wrist Watch Seiko",
                    description: "Metal link strap analog watch found near cafeteria counter",
                    found_location: "Student Center",
                    found_date: "22-08-2026",
                    status: "AVAILABLE",
                    created_at: "2026-08-22 12:20:00"
                },
                {
                    found_item_id: 4,
                    user_id: 5,
                    item_name: "Black Leather Wallet",
                    description: "Contains campus transit card and student discount pass",
                    found_location: "Student Dining Hall",
                    found_date: "23-08-2026",
                    status: "AVAILABLE",
                    created_at: "2026-08-23 13:05:00"
                },
                {
                    found_item_id: 5,
                    user_id: 3,
                    item_name: "Sony Wireless Headphones WH-1000XM4",
                    description: "Silver noise-cancelling headphones in zip case",
                    found_location: "Central Library Room 302",
                    found_date: "24-08-2026",
                    status: "AVAILABLE",
                    created_at: "2026-08-24 17:15:00"
                },
                {
                    found_item_id: 6,
                    user_id: 1,
                    item_name: "Blue Spiral Notebook",
                    description: "Data Structures & Algorithms lecture notes and sketches",
                    found_location: "Computer Science Lab 4",
                    found_date: "25-08-2026",
                    status: "CLAIMED",
                    created_at: "2026-08-25 10:30:00"
                },
                {
                    found_item_id: 7,
                    user_id: 3,
                    item_name: "Hydro Flask Travel Mug 16oz",
                    description: "Olive green commuter mug with sip lid",
                    found_location: "Auditorium North Wing",
                    found_date: "21-08-2026",
                    status: "AVAILABLE",
                    created_at: "2026-08-21 15:50:00"
                }
            ],
            lostItems: [
                {
                    lost_item_id: 1,
                    user_id: 1,
                    item_name: "HP Laptop Charger 65W USB-C",
                    category: "Electronics",
                    description: "Black fast charger forgotten on study carrel desk",
                    lost_location: "Library 1st Floor",
                    lost_date: "24-08-2026",
                    status: "SEARCHING",
                    created_at: "2026-08-24 11:20:00"
                },
                {
                    lost_item_id: 2,
                    user_id: 4,
                    item_name: "MacBook Air M2 13-inch",
                    category: "Electronics",
                    description: "Space Gray with computer science club stickers on lid",
                    lost_location: "Central Library 3rd Floor",
                    lost_date: "24-08-2026",
                    status: "FOUND",
                    created_at: "2026-08-24 13:45:00"
                },
                {
                    lost_item_id: 3,
                    user_id: 3,
                    item_name: "Wireless Presentation Clicker",
                    category: "Electronics",
                    description: "Logitech red laser presenter used in lecture hall",
                    lost_location: "Physics Lecture Hall 101",
                    lost_date: "22-08-2026",
                    status: "SEARCHING",
                    created_at: "2026-08-22 10:05:00"
                },
                {
                    lost_item_id: 4,
                    user_id: 5,
                    item_name: "Campus Smart ID Card & Lanyard",
                    category: "Identification & Cards",
                    description: "Student RFID badge inside blue university lanyard",
                    lost_location: "Sports Gymnasium",
                    lost_date: "25-08-2026",
                    status: "COLLECTED",
                    created_at: "2026-08-25 09:10:00"
                },
                {
                    lost_item_id: 5,
                    user_id: 1,
                    item_name: "Organic Chemistry Lab Binder",
                    category: "Books & Stationery",
                    description: "Green 3-ring binder containing reaction diagrams",
                    lost_location: "Chemistry Block Lab 3",
                    lost_date: "23-08-2026",
                    status: "SEARCHING",
                    created_at: "2026-08-23 15:25:00"
                }
            ],
            notifications: [
                {
                    notification_id: 1,
                    user_id: 1,
                    message: "Welcome to the University Lost & Found portal. You can track all your reports here.",
                    is_read: 1,
                    created_at: "2026-08-20 09:30:05"
                },
                {
                    notification_id: 2,
                    user_id: 4,
                    message: "Good news! Your lost MacBook Air M2 has been found by campus staff. Please visit Admin desk.",
                    is_read: 1,
                    created_at: "2026-08-24 16:00:00"
                },
                {
                    notification_id: 3,
                    user_id: 5,
                    message: "Your Campus Smart ID Card & Lanyard has been marked as collected.",
                    is_read: 1,
                    created_at: "2026-08-25 14:20:00"
                },
                {
                    notification_id: 4,
                    user_id: 1,
                    message: "Reminder: Your reported HP Laptop Charger is actively being searched for.",
                    is_read: 0,
                    created_at: "2026-08-24 18:00:00"
                }
            ]
        };
    }

    function loadState() {
        try {
            const raw = localStorage.getItem(STORAGE_KEY);
            if (!raw) {
                const seed = getSeedState();
                saveState(seed);
                return seed;
            }
            const parsed = JSON.parse(raw);
            if (!parsed || !Array.isArray(parsed.users) || !Array.isArray(parsed.lostItems)) {
                const seed = getSeedState();
                saveState(seed);
                return seed;
            }
            return parsed;
        } catch (e) {
            return getSeedState();
        }
    }

    function saveState(state) {
        localStorage.setItem(STORAGE_KEY, JSON.stringify(state));
    }

    function nowTimestamp() {
        const d = new Date();
        const pad = (n) => String(n).padStart(2, "0");
        return `${d.getFullYear()}-${pad(d.getMonth() + 1)}-${pad(d.getDate())} ${pad(d.getHours())}:${pad(d.getMinutes())}:${pad(d.getSeconds())}`;
    }

    function escapeHtml(val) {
        return String(val == null ? "" : val)
            .replace(/&/g, "&amp;")
            .replace(/</g, "&lt;")
            .replace(/>/g, "&gt;")
            .replace(/"/g, "&quot;")
            .replace(/'/g, "&#39;");
    }

    function getCurrentUser(state) {
        if (!state.currentUserId) return null;
        return state.users.find((u) => u.user_id === state.currentUserId) || null;
    }

    function pushFlash(message, category) {
        const list = getPendingFlashes();
        list.push({ message: message, category: category || "success" });
        sessionStorage.setItem(FLASH_KEY, JSON.stringify(list));
    }

    function getPendingFlashes() {
        try {
            const raw = sessionStorage.getItem(FLASH_KEY);
            return raw ? JSON.parse(raw) : [];
        } catch (e) {
            return [];
        }
    }

    function consumeFlashes() {
        const list = getPendingFlashes();
        sessionStorage.removeItem(FLASH_KEY);
        return list;
    }

    function renderFlashBanner(flashes) {
        if (!flashes || !flashes.length) return;
        const container = document.querySelector("main.main-wrapper .container");
        if (!container) return;

        let flashWrap = container.querySelector(".flash-container");
        if (!flashWrap) {
            flashWrap = document.createElement("div");
            flashWrap.className = "flash-container";
            container.insertBefore(flashWrap, container.firstChild);
        }

        flashWrap.innerHTML = flashes
            .map((f) => {
                const icon = f.category === "success"
                    ? '<svg class="svg-alert" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><polyline points="20 6 9 17 4 12"/></svg>'
                    : '<svg class="svg-alert" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="10"/><line x1="12" y1="8" x2="12" y2="12"/><line x1="12" y1="16" x2="12.01" y2="16"/></svg>';
                return `<div class="flash-alert flash-${escapeHtml(f.category)}"><span class="flash-icon">${icon}</span><span class="flash-text">${escapeHtml(f.message)}</span></div>`;
            })
            .join("");
    }

    function getPageName() {
        const file = (window.location.pathname.split("/").pop() || "index.html").toLowerCase();
        if (!file || file === "") return "index.html";
        return file;
    }

    function computeAggregates(state, userId, isAdmin) {
        const lostScope = isAdmin || !userId
            ? state.lostItems
            : state.lostItems.filter((i) => i.user_id === userId);
        const foundScope = state.foundItems;

        const totalLost = lostScope.length;
        const lostSearching = lostScope.filter((i) => i.status === "SEARCHING").length;
        const lostFound = lostScope.filter((i) => i.status === "FOUND").length;
        const lostCollected = lostScope.filter((i) => i.status === "COLLECTED").length;
        const resolvedLost = lostFound + lostCollected;
        const recoveryRate = totalLost > 0 ? Number(((resolvedLost / totalLost) * 100).toFixed(1)) : 0;

        const totalFound = foundScope.length;
        const foundAvailable = foundScope.filter((i) => i.status === "AVAILABLE").length;
        const foundClaimed = foundScope.filter((i) => i.status === "CLAIMED").length;
        const foundDisposed = foundScope.filter((i) => i.status === "DISPOSED").length;

        const catMap = {};
        lostScope.forEach((i) => {
            const cat = i.category || "General";
            catMap[cat] = (catMap[cat] || 0) + 1;
        });
        const categoryDistribution = Object.entries(catMap)
            .map(([category, count]) => ({ category, count }))
            .sort((a, b) => b.count - a.count);

        const locMap = {};
        lostScope.forEach((i) => {
            if (i.lost_location) locMap[i.lost_location] = (locMap[i.lost_location] || 0) + 1;
        });
        if (isAdmin || !userId) {
            foundScope.forEach((i) => {
                if (i.found_location) locMap[i.found_location] = (locMap[i.found_location] || 0) + 1;
            });
        }
        const locationHotspots = Object.entries(locMap)
            .map(([location, count]) => ({ location, count }))
            .sort((a, b) => b.count - a.count)
            .slice(0, 6);

        const notifsScope = isAdmin || !userId
            ? state.notifications
            : state.notifications.filter((n) => n.user_id === userId);

        return {
            total_lost: totalLost,
            lost_searching: lostSearching,
            lost_found: lostFound,
            lost_collected: lostCollected,
            resolved_lost: resolvedLost,
            recovery_rate: recoveryRate,
            total_found: totalFound,
            found_available: foundAvailable,
            found_claimed: foundClaimed,
            found_disposed: foundDisposed,
            total_users: state.users.length,
            student_count: state.users.filter((u) => u.role === "student").length,
            faculty_count: state.users.filter((u) => u.role === "faculty").length,
            admin_count: state.users.filter((u) => u.role === "admin").length,
            total_notifications: notifsScope.length,
            unread_notifications: notifsScope.filter((n) => n.is_read === 0).length,
            category_distribution: categoryDistribution,
            location_hotspots: locationHotspots
        };
    }

    function logoutUser() {
        const state = loadState();
        state.currentUserId = null;
        saveState(state);
        pushFlash("You have been signed out.", "success");
        window.location.href = "index.html";
    }

    function updateNavbar(state, currentUser, pageName) {
        const navMenu = document.querySelector("header.navbar .nav-menu");
        const navAuthGroup = document.querySelector("header.navbar .nav-auth-group");
        if (!navMenu || !navAuthGroup) return;

        const isAuth = Boolean(currentUser);
        const isAdmin = isAuth && currentUser.role === "admin";
        const unreadCount = isAuth
            ? state.notifications.filter((n) => n.user_id === currentUser.user_id && n.is_read === 0).length
            : 0;

        const active = (target) => (pageName === target ? "active" : "");

        let menuHtml = `
            <a href="index.html" class="nav-item ${active("index.html")}">
                <svg class="svg-nav" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                    <path d="m3 9 9-7 9 7v11a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/>
                    <polyline points="9 22 9 12 15 12 15 22"/>
                </svg>
                Home
            </a>`;

        if (isAuth) {
            menuHtml += `
                <a href="dashboard.html" class="nav-item ${active("dashboard.html")}">
                    <svg class="svg-nav" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                        <rect x="3" y="3" width="7" height="7"/>
                        <rect x="14" y="3" width="7" height="7"/>
                        <rect x="14" y="14" width="7" height="7"/>
                        <rect x="3" y="14" width="7" height="7"/>
                    </svg>
                    Dashboard
                </a>
                <a href="browse.html" class="nav-item ${active("browse.html")}">
                    <svg class="svg-nav" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                        <circle cx="11" cy="11" r="8"/>
                        <line x1="21" y1="21" x2="16.65" y2="16.65"/>
                    </svg>
                    Browse Items
                </a>`;

            if (isAdmin) {
                menuHtml += `
                    <a href="report.html" class="nav-item ${active("report.html")}">
                        <svg class="svg-nav" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                            <circle cx="12" cy="12" r="10"/>
                            <line x1="12" y1="8" x2="12" y2="16"/>
                            <line x1="8" y1="12" x2="16" y2="12"/>
                        </svg>
                        Register Found Item
                    </a>`;
            } else {
                menuHtml += `
                    <a href="report.html" class="nav-item ${active("report.html")}">
                        <svg class="svg-nav" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                            <circle cx="12" cy="12" r="10"/>
                            <line x1="12" y1="8" x2="12" y2="16"/>
                            <line x1="8" y1="12" x2="16" y2="12"/>
                        </svg>
                        Report Lost Item
                    </a>
                    <a href="my_reports.html" class="nav-item ${active("my_reports.html")}">
                        <svg class="svg-nav" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                            <path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/>
                            <polyline points="14 2 14 8 20 8"/>
                            <line x1="16" y1="13" x2="8" y2="13"/>
                            <line x1="16" y1="17" x2="8" y2="17"/>
                            <polyline points="10 9 9 9 8 9"/>
                        </svg>
                        My Reports
                    </a>`;
            }

            const badge = unreadCount > 0 ? `<span class="nav-badge">${unreadCount}</span>` : "";
            menuHtml += `
                <a href="notifications.html" class="nav-item ${active("notifications.html")}">
                    <svg class="svg-nav" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                        <path d="M18 8A6 6 0 0 0 6 8c0 7-3 9-3 9h18s-3-2-3-9"/>
                        <path d="M13.73 21a2 2 0 0 1-3.46 0"/>
                    </svg>
                    Notifications
                    ${badge}
                </a>`;

            if (isAdmin) {
                menuHtml += `
                    <a href="admin.html" class="nav-item ${active("admin.html")}">
                        <svg class="svg-nav" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                            <path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/>
                        </svg>
                        Admin
                    </a>`;
            }
        }
        navMenu.innerHTML = menuHtml;

        if (isAuth) {
            navAuthGroup.innerHTML = `
                <div class="nav-profile-wrapper" id="navProfileWrapper">
                    <button type="button" class="nav-profile-btn" id="navProfileBtn" aria-haspopup="true" aria-expanded="false" aria-label="${escapeHtml(currentUser.name)}">
                        <svg class="svg-profile-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                            <path d="M20 21v-2a4 4 0 0 0-4-4H8a4 4 0 0 0-4 4v2"/>
                            <circle cx="12" cy="7" r="4"/>
                        </svg>
                    </button>
                    <div class="nav-profile-tooltip" role="tooltip">${escapeHtml(currentUser.name)}</div>
                    <div class="nav-profile-dropdown" id="navProfileDropdown" role="menu">
                        <div class="profile-dropdown-header">
                            <div class="profile-dropdown-name">${escapeHtml(currentUser.name)}</div>
                            <div class="profile-dropdown-email">${escapeHtml(currentUser.email)}</div>
                            <span class="nav-role-pill role-pill-${escapeHtml(currentUser.role)}">${escapeHtml(currentUser.role.toUpperCase())}</span>
                        </div>
                        <div class="profile-dropdown-divider"></div>
                        <a href="#logout" id="ghPagesLogoutLink" class="profile-dropdown-logout" role="menuitem">
                            <svg class="svg-btn-sm" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                                <path d="M9 21H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h4"/>
                                <polyline points="16 17 21 12 16 7"/>
                                <line x1="21" y1="12" x2="9" y2="12"/>
                            </svg>
                            Logout
                        </a>
                    </div>
                </div>`;

            const wrapper = document.getElementById("navProfileWrapper");
            const btn = document.getElementById("navProfileBtn");
            const logoutLink = document.getElementById("ghPagesLogoutLink");
            if (wrapper && btn) {
                btn.addEventListener("click", (e) => {
                    e.stopPropagation();
                    const isOpen = wrapper.classList.toggle("open");
                    btn.setAttribute("aria-expanded", isOpen ? "true" : "false");
                });
                document.addEventListener("click", (e) => {
                    if (!wrapper.contains(e.target)) {
                        wrapper.classList.remove("open");
                        btn.setAttribute("aria-expanded", "false");
                    }
                });
            }
            if (logoutLink) {
                logoutLink.addEventListener("click", (e) => {
                    e.preventDefault();
                    logoutUser();
                });
            }
        } else {
            navAuthGroup.innerHTML = `
                <a href="login.html" class="btn btn-secondary btn-sm ${active("login.html")}">Sign In</a>
                <a href="register.html" class="btn btn-primary btn-sm ${active("register.html")}">Register</a>`;
        }
    }

    function initLandingPage(state, currentUser) {
        const isAuth = Boolean(currentUser);
        const isAdmin = isAuth && currentUser.role === "admin";
        const ag = computeAggregates(state, null, true);

        const statBoxes = document.querySelectorAll(".landing-stat-box");
        if (statBoxes.length >= 2) {
            const val0 = statBoxes[0].querySelector(".landing-stat-value");
            if (val0) val0.textContent = String(ag.found_available);
            const val1 = statBoxes[1].querySelector(".landing-stat-value");
            const hint1 = statBoxes[1].querySelector(".landing-stat-hint");
            if (val1) val1.textContent = `${ag.recovery_rate}%`;
            if (hint1) hint1.textContent = `${ag.resolved_lost} reports resolved`;
        }

        const ctaGroup = document.querySelector(".landing-hero .landing-cta-group");
        if (ctaGroup) {
            if (isAuth) {
                const actionBtn = isAdmin
                    ? `<a href="report.html" class="btn btn-secondary btn-lg">Register Found Item</a>
                       <a href="admin.html" class="btn btn-secondary btn-lg">Admin Console</a>`
                    : `<a href="report.html" class="btn btn-secondary btn-lg">Report Lost Item</a>`;
                ctaGroup.innerHTML = `
                    <a href="dashboard.html" class="btn btn-primary btn-lg">Open My Dashboard</a>
                    ${actionBtn}
                    <a href="browse.html" class="btn btn-secondary btn-lg">Browse Found Items</a>`;
            }
        }

        const cards = document.querySelectorAll("main.main-wrapper .container > section.card");
        const bottomCard = cards[cards.length - 1];
        if (!bottomCard) return;

        if (isAdmin) {
            const recentFound = state.foundItems.filter((i) => i.status === "AVAILABLE").slice(0, 4);
            const rows = recentFound.length
                ? recentFound.map((item) => `
                    <tr>
                        <td class="text-mono">#${item.found_item_id}</td>
                        <td><strong>${escapeHtml(item.item_name)}</strong>${item.description ? `<div class="table-subtext">${escapeHtml(item.description)}</div>` : ""}</td>
                        <td>${escapeHtml(item.found_location || "—")}</td>
                        <td>${escapeHtml(item.found_date || "—")}</td>
                        <td><span class="status-badge status-${escapeHtml(item.status.toLowerCase())}">${escapeHtml(item.status)}</span></td>
                    </tr>`).join("")
                : '<tr><td colspan="5" class="table-empty">No available found items currently cataloged.</td></tr>';

            bottomCard.className = "card";
            bottomCard.style.cssText = "";
            bottomCard.innerHTML = `
                <div class="card-header">
                    <div class="header-with-icon">
                        <svg class="svg-header" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M21 8a2 2 0 0 0-1-1.73l-7-4a2 2 0 0 0-2 0l-7 4A2 2 0 0 0 3 8v8a2 2 0 0 0 1 1.73l7 4a2 2 0 0 0 2 0l7-4A2 2 0 0 0 21 16Z"/></svg>
                        <h2 class="card-title">Recently Found Campus Items</h2>
                    </div>
                    <a href="browse.html" class="btn btn-secondary btn-sm">View All Inventory</a>
                </div>
                <div class="table-container">
                    <table class="app-table">
                        <thead><tr><th>ID</th><th>Item Name</th><th>Found Location</th><th>Found Date</th><th>Status</th></tr></thead>
                        <tbody>${rows}</tbody>
                    </table>
                </div>`;
        } else if (isAuth) {
            bottomCard.className = "card luxury-card";
            bottomCard.style.cssText = "padding: 20px 24px; display: flex; align-items: center; justify-content: space-between; flex-wrap: wrap; gap: 12px;";
            bottomCard.innerHTML = `
                <div>
                    <h2 class="card-title" style="margin-bottom: 4px;">Welcome Back, ${escapeHtml(currentUser.name)}</h2>
                    <p class="text-muted text-sm">Manage your personal lost item reports, view recovery alerts, and monitor your account dashboard.</p>
                </div>
                <div class="landing-cta-group">
                    <a href="dashboard.html" class="btn btn-primary btn-sm">My Dashboard</a>
                    <a href="my_reports.html" class="btn btn-secondary btn-sm">My Reports</a>
                    <a href="report.html" class="btn btn-secondary btn-sm">Report Lost Item</a>
                </div>`;
        }
    }

    function initLoginPage(state, currentUser) {
        if (currentUser) {
            window.location.href = currentUser.role === "admin" ? "admin.html" : "dashboard.html";
            return;
        }

        const form = document.querySelector("form.styled-form");
        if (!form) return;

        function attemptLogin(email, password) {
            const cleanEmail = (email || "").trim().toLowerCase();
            const matched = state.users.find(
                (u) => u.email.toLowerCase() === cleanEmail && u.password === password
            );
            if (!matched) {
                renderFlashBanner([{ message: "Invalid email or password.", category: "error" }]);
                return;
            }
            state.currentUserId = matched.user_id;
            saveState(state);
            pushFlash(`Welcome back, ${matched.name}!`, "success");
            window.location.href = matched.role === "admin" ? "admin.html" : "dashboard.html";
        }

        form.addEventListener("submit", (e) => {
            e.preventDefault();
            const email = document.getElementById("email").value;
            const password = document.getElementById("password").value;
            attemptLogin(email, password);
        });

        window.selectDemoRole = function (email, password) {
            const emailInput = document.getElementById("email");
            const passwordInput = document.getElementById("password");
            if (emailInput && passwordInput) {
                emailInput.value = email;
                passwordInput.value = password;
                attemptLogin(email, password);
            }
        };
    }

    function initRegisterPage(state, currentUser) {
        if (currentUser) {
            window.location.href = "dashboard.html";
            return;
        }
        const form = document.querySelector("form.styled-form");
        if (!form) return;

        form.addEventListener("submit", (e) => {
            e.preventDefault();
            const name = document.getElementById("name").value.trim();
            const role = (document.getElementById("role").value || "student").trim().toLowerCase();
            const email = document.getElementById("email").value.trim().toLowerCase();
            const password = document.getElementById("password").value;
            const confirm = document.getElementById("confirm_password").value;

            if (name.length < 2) {
                renderFlashBanner([{ message: "Full name must be at least 2 characters.", category: "error" }]);
                return;
            }
            if (!/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(email)) {
                renderFlashBanner([{ message: "Please enter a valid university email address.", category: "error" }]);
                return;
            }
            if (role !== "student" && role !== "faculty") {
                renderFlashBanner([{ message: "Role must be either Student or Faculty.", category: "error" }]);
                return;
            }
            if (password.length < 6) {
                renderFlashBanner([{ message: "Password must be at least 6 characters long.", category: "error" }]);
                return;
            }
            if (password !== confirm) {
                renderFlashBanner([{ message: "Passwords do not match.", category: "error" }]);
                return;
            }
            if (state.users.some((u) => u.email.toLowerCase() === email)) {
                renderFlashBanner([{ message: "An account with this email is already registered.", category: "error" }]);
                return;
            }

            const newUserId = state.nextIds.user++;
            const ts = nowTimestamp();
            state.users.push({
                user_id: newUserId,
                name: name,
                email: email,
                password: password,
                role: role,
                created_at: ts
            });
            state.notifications.unshift({
                notification_id: state.nextIds.notification++,
                user_id: newUserId,
                message: `Welcome to the University Lost & Found portal, ${name}! Your ${role} account is active.`,
                is_read: 0,
                created_at: ts
            });
            state.currentUserId = newUserId;
            saveState(state);
            pushFlash(`Account created successfully! Welcome, ${name}.`, "success");
            window.location.href = "dashboard.html";
        });
    }

    function initAdminLoginPage(state, currentUser) {
        if (currentUser && currentUser.role === "admin") {
            window.location.href = "admin.html";
            return;
        }
        const form = document.querySelector("form.styled-form");
        if (!form) return;

        form.addEventListener("submit", (e) => {
            e.preventDefault();
            const pwd = document.getElementById("password").value;
            if (pwd === "admin@123") {
                const adminUser = state.users.find((u) => u.role === "admin");
                if (adminUser) {
                    state.currentUserId = adminUser.user_id;
                    saveState(state);
                }
                pushFlash("Admin credentials verified.", "success");
                window.location.href = "admin.html";
            } else {
                renderFlashBanner([{ message: "Invalid admin password. Try 'admin@123'.", category: "error" }]);
            }
        });
    }

    function initDashboardPage(state, currentUser) {
        if (!currentUser) {
            pushFlash("Please sign in to access this page.", "error");
            window.location.href = "login.html";
            return;
        }

        const isAdmin = currentUser.role === "admin";
        const isFaculty = currentUser.role === "faculty";
        const ag = computeAggregates(state, currentUser.user_id, isAdmin);

        // 1. Update page title, pretitle, heading, subtitle, header actions
        document.title = `${isAdmin ? "Operations & DBMS Analytics Dashboard" : isFaculty ? "Faculty Dashboard" : "Student Dashboard"} | University Lost & Found`;
        const pretitleSpan = document.querySelector(".dashboard-header .header-pretitle span:last-child");
        if (pretitleSpan) {
            pretitleSpan.textContent = isAdmin ? "LIVE SYSTEM TELEMETRY \u2022 SQLite WAL MODE" : "LIVE PERSONAL TELEMETRY \u2022 ACCOUNT PORTAL";
        }
        const titleEl = document.querySelector(".dashboard-header .page-title");
        if (titleEl) {
            titleEl.textContent = isAdmin
                ? "University Lost & Found Master Dashboard"
                : isFaculty
                    ? "Faculty Academic Custody Master Dashboard"
                    : "Student Personal Master Dashboard";
        }
        const subtitleEl = document.querySelector(".dashboard-header .page-subtitle");
        if (subtitleEl) {
            subtitleEl.textContent = isAdmin
                ? "Comprehensive operational metrics, cross-entity relational registries, and internal database performance metrics."
                : isFaculty
                    ? "Academic department custody tracking, classroom forgotten articles, and personal reports."
                    : "Monitor your personal lost item reports, department recovery status, and claim notifications.";
        }
        const headerActions = document.querySelector(".dashboard-header .header-actions");
        if (headerActions) {
            headerActions.innerHTML = isAdmin
                ? `<a href="report.html" class="btn btn-primary btn-sm">Register Found Item</a>
                   <a href="browse.html" class="btn btn-secondary btn-sm">Browse Catalog</a>
                   <a href="admin.html" class="btn btn-secondary btn-sm">Admin Console</a>`
                : `<a href="report.html" class="btn btn-primary btn-sm">Report Lost Item</a>
                   <a href="browse.html" class="btn btn-secondary btn-sm">Browse Catalog</a>`;
        }

        // 2. KPI Cards
        const kpiGrid = document.querySelector(".kpi-grid");
        if (kpiGrid) {
            const card2Html = isAdmin ? `
                <div class="kpi-card card-found">
                    <div class="kpi-header">
                        <span class="kpi-label">FOUND INVENTORY</span>
                        <span class="kpi-icon-wrap icon-blue">
                            <svg class="svg-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                                <path d="M21 8a2 2 0 0 0-1-1.73l-7-4a2 2 0 0 0-2 0l-7 4A2 2 0 0 0 3 8v8a2 2 0 0 0 1 1.73l7 4a2 2 0 0 0 2 0l7-4A2 2 0 0 0 21 16Z"/>
                                <path d="m3.3 7 8.7 5 8.7-5"/><path d="M12 22V12"/>
                            </svg>
                        </span>
                    </div>
                    <div class="kpi-value">${ag.total_found}</div>
                    <div class="kpi-subtext">Items turned in to the Lost &amp; Found department</div>
                    <div class="kpi-breakdown">
                        <span class="kpi-chip chip-available"><strong>${ag.found_available}</strong> Available</span>
                        <span class="kpi-chip chip-claimed"><strong>${ag.found_claimed}</strong> Claimed</span>
                        <span class="kpi-chip chip-disposed"><strong>${ag.found_disposed}</strong> Disposed</span>
                    </div>
                </div>` : "";

            const card4Html = isAdmin ? `
                <div class="kpi-card card-community">
                    <div class="kpi-header">
                        <span class="kpi-label">REGISTERED USERS &amp; ALERTS</span>
                        <div class="header-actions">
                            <span class="badge badge-success">ADMIN UNLOCKED</span>
                            <a href="#logout" id="dashAdminLockBtn" class="btn-icon-tiny" title="Lock admin session">
                                <svg class="svg-inline" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                                    <rect x="3" y="11" width="18" height="11" rx="2" ry="2"/>
                                    <path d="M7 11V7a5 5 0 0 1 10 0v4"/>
                                </svg>
                            </a>
                        </div>
                    </div>
                    <div class="kpi-value">${ag.total_users} <span class="kpi-unit">Users</span></div>
                    <div class="kpi-subtext">${ag.total_notifications} dispatch logs (${ag.unread_notifications} unread)</div>
                    <div class="kpi-breakdown">
                        <span class="kpi-chip chip-role-student"><strong>${ag.student_count}</strong> Students</span>
                        <span class="kpi-chip chip-role-faculty"><strong>${ag.faculty_count}</strong> Faculty</span>
                        <span class="kpi-chip chip-role-admin"><strong>${ag.admin_count}</strong> Admin</span>
                    </div>
                </div>` : `
                <div class="kpi-card card-community">
                    <div class="kpi-header">
                        <span class="kpi-label">MY ACCOUNT &amp; ALERTS</span>
                        <span class="badge badge-success">${escapeHtml(currentUser.role.toUpperCase())}</span>
                    </div>
                    <div class="kpi-value" style="font-size: 18px; line-height: 1.3;">${escapeHtml(currentUser.name)}</div>
                    <div class="kpi-subtext">${escapeHtml(currentUser.email)}</div>
                    <div class="kpi-breakdown">
                        <span class="kpi-chip chip-searching"><strong>${ag.total_lost}</strong> My Reports</span>
                        <span class="kpi-chip chip-found"><strong>${ag.total_notifications}</strong> Alerts (${ag.unread_notifications} unread)</span>
                    </div>
                </div>`;

            kpiGrid.innerHTML = `
                <div class="kpi-card card-lost">
                    <div class="kpi-header">
                        <span class="kpi-label">${isAdmin ? "TOTAL LOST REPORTS" : "MY LOST REPORTS"}</span>
                        <span class="kpi-icon-wrap icon-amber">
                            <svg class="svg-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                                <circle cx="11" cy="11" r="8"/><line x1="21" y1="21" x2="16.65" y2="16.65"/>
                            </svg>
                        </span>
                    </div>
                    <div class="kpi-value">${ag.total_lost}</div>
                    <div class="kpi-subtext">${isAdmin ? "Cumulative reports submitted by campus students &amp; staff" : "Reports submitted under your personal account"}</div>
                    <div class="kpi-breakdown">
                        <span class="kpi-chip chip-searching"><strong>${ag.lost_searching}</strong> Searching</span>
                        <span class="kpi-chip chip-found"><strong>${ag.lost_found}</strong> Found</span>
                        <span class="kpi-chip chip-collected"><strong>${ag.lost_collected}</strong> Collected</span>
                    </div>
                </div>
                ${card2Html}
                <div class="kpi-card card-recovery">
                    <div class="kpi-header">
                        <span class="kpi-label">RECOVERY / RESOLUTION RATE</span>
                        <span class="kpi-icon-wrap icon-green">
                            <svg class="svg-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                                <path d="M22 11.08V12a10 10 0 1 1-5.93-9.14"/><polyline points="22 4 12 14.01 9 11.01"/>
                            </svg>
                        </span>
                    </div>
                    <div class="kpi-value">${ag.recovery_rate}%</div>
                    <div class="kpi-subtext">${ag.resolved_lost} of ${ag.total_lost} lost reports resolved or matched</div>
                    <div class="recovery-meter"><div class="recovery-fill" style="width: ${ag.recovery_rate}%;"></div></div>
                </div>
                ${card4Html}`;

            const lockBtn = document.getElementById("dashAdminLockBtn");
            if (lockBtn) {
                lockBtn.addEventListener("click", (e) => {
                    e.preventDefault();
                    logoutUser();
                });
            }
        }

        // 3. Analytics cards & Chart.js hydration
        const catCountBadge = document.querySelector(".dashboard-analytics-row .analytics-card:first-child .badge");
        if (catCountBadge) catCountBadge.textContent = `${ag.category_distribution.length} Categories`;

        const catBody = document.querySelector(".dashboard-analytics-row .analytics-card:first-child .card-body");
        if (catBody) {
            if (ag.category_distribution.length) {
                const barsHtml = ag.category_distribution.map((cat, idx) => {
                    const pct = ag.total_lost > 0 ? ((cat.count / ag.total_lost) * 100).toFixed(1) : 0;
                    const color = CHART_PALETTE[idx % CHART_PALETTE.length];
                    return `
                        <div class="category-bar-item cat-item-interactive">
                            <div class="cat-info">
                                <span class="cat-name"><span class="chart-legend-dot" style="background-color: ${color};"></span>${escapeHtml(cat.category)}</span>
                                <span class="cat-count"><strong>${cat.count}</strong> (${pct}%)</span>
                            </div>
                            <div class="progress-track"><div class="progress-bar-val" style="width: ${pct}%; background: ${color};"></div></div>
                        </div>`;
                }).join("");
                catBody.innerHTML = `
                    <div class="category-chart-split">
                        <div class="chart-canvas-wrapper">
                            <canvas id="categoryChart" data-total-lost="${ag.total_lost}"></canvas>
                            <div id="chartCenterStats" class="chart-center-stats">
                                <div class="center-num">${ag.total_lost}</div>
                                <div class="center-text">Total Lost</div>
                            </div>
                        </div>
                        <div class="category-bars">${barsHtml}</div>
                    </div>`;
            } else {
                catBody.innerHTML = '<p class="text-muted text-sm">No category distribution data available.</p>';
            }
        }

        const hotBody = document.querySelector(".dashboard-analytics-row .analytics-card:last-child .card-body");
        if (hotBody) {
            if (ag.location_hotspots.length) {
                const listHtml = ag.location_hotspots.map((loc, idx) => `
                    <div class="hotspot-item">
                        <div class="hotspot-rank">#${idx + 1}</div>
                        <div class="hotspot-details">
                            <div class="hotspot-name">${escapeHtml(loc.location)}</div>
                            <div class="hotspot-meta">Reported lost or turned-in found location</div>
                        </div>
                        <span class="badge badge-info">${loc.count} records</span>
                    </div>`).join("");
                hotBody.innerHTML = `
                    <div class="chart-canvas-wrapper" style="height: 140px; margin-bottom: 14px;">
                        <canvas id="hotspotsChart"></canvas>
                    </div>
                    <div class="hotspots-list">${listHtml}</div>`;
            } else {
                hotBody.innerHTML = '<p class="text-muted text-sm">No location incidents recorded yet.</p>';
            }
        }

        const catJsonEl = document.getElementById("categoryDataJson");
        const hotJsonEl = document.getElementById("hotspotsDataJson");
        if (catJsonEl) catJsonEl.textContent = JSON.stringify(ag.category_distribution);
        if (hotJsonEl) hotJsonEl.textContent = JSON.stringify(ag.location_hotspots);

        renderDashboardCharts(ag);

        // 4. Master Detail Tabs (role-scoped)
        const lostScope = isAdmin ? state.lostItems : state.lostItems.filter((i) => i.user_id === currentUser.user_id);
        const foundScope = isAdmin ? state.foundItems : [];
        const userScope = isAdmin ? state.users : [currentUser];
        const notifScope = isAdmin ? state.notifications : state.notifications.filter((n) => n.user_id === currentUser.user_id);

        const tabsNav = document.querySelector(".tabs-nav-bar");
        if (tabsNav) {
            const foundTabBtn = tabsNav.querySelector("button[onclick*='found-tab']");
            const dbTabBtn = tabsNav.querySelector("button[onclick*='db-tab']");
            const lostTabBtn = tabsNav.querySelector("button[onclick*='lost-tab']");
            const usersTabBtn = tabsNav.querySelector("button[onclick*='users-tab']");
            const notifsTabBtn = tabsNav.querySelector("button[onclick*='notifs-tab']");

            if (foundTabBtn) foundTabBtn.style.display = isAdmin ? "" : "none";
            if (dbTabBtn) dbTabBtn.style.display = isAdmin ? "" : "none";

            if (lostTabBtn) {
                lostTabBtn.innerHTML = `
                    <svg class="svg-tab" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="11" cy="11" r="8"/><line x1="21" y1="21" x2="16.65" y2="16.65"/></svg>
                    ${isAdmin ? "Lost Items Registry" : "My Lost Reports"}
                    <span class="tab-count-badge">${lostScope.length}</span>`;
            }
            if (foundTabBtn && isAdmin) {
                const badge = foundTabBtn.querySelector(".tab-count-badge");
                if (badge) badge.textContent = String(foundScope.length);
            }
            if (usersTabBtn) {
                usersTabBtn.innerHTML = `
                    <svg class="svg-tab" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M17 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/></svg>
                    ${isAdmin ? "Registered Users &amp; Roles" : "My Account Profile"}
                    <span class="tab-count-badge">${userScope.length}</span>`;
            }
            if (notifsTabBtn) {
                notifsTabBtn.innerHTML = `
                    <svg class="svg-tab" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M18 8A6 6 0 0 0 6 8c0 7-3 9-3 9h18s-3-2-3-9"/><path d="M13.73 21a2 2 0 0 1-3.46 0"/></svg>
                    ${isAdmin ? "Notification Logs" : "My Notifications"}
                    <span class="tab-count-badge">${notifScope.length}</span>`;
            }
        }

        const lostTbody = document.querySelector("#lostItemsTable tbody");
        if (lostTbody) {
            lostTbody.innerHTML = lostScope.length
                ? lostScope.map((item) => {
                    const owner = state.users.find((u) => u.user_id === item.user_id) || { name: "Unknown", email: "", role: "student" };
                    return `
                        <tr>
                            <td class="text-mono">#${item.lost_item_id}</td>
                            <td><strong>${escapeHtml(item.item_name)}</strong>${item.description ? `<div class="table-subtext">${escapeHtml(item.description)}</div>` : ""}</td>
                            <td><span class="badge badge-neutral">${escapeHtml(item.category || "General")}</span></td>
                            <td><span class="user-chip">${escapeHtml(owner.name)}</span><div class="table-subtext">${escapeHtml(owner.email)} (${escapeHtml(owner.role)})</div></td>
                            <td>${escapeHtml(item.lost_location)}</td>
                            <td>${escapeHtml(item.lost_date)}</td>
                            <td><span class="status-badge status-${escapeHtml(item.status.toLowerCase())}">${escapeHtml(item.status)}</span></td>
                            <td class="text-muted text-xs">${escapeHtml(item.created_at)}</td>
                        </tr>`;
                }).join("")
                : '<tr><td colspan="8" class="table-empty">No lost item reports currently recorded for your account.</td></tr>';
        }

        const foundTabDiv = document.getElementById("found-tab");
        if (foundTabDiv) {
            if (!isAdmin) {
                foundTabDiv.style.display = "none";
            } else {
                const foundTbody = document.querySelector("#foundItemsTable tbody");
                if (foundTbody) {
                    foundTbody.innerHTML = foundScope.length
                        ? foundScope.map((item) => `
                            <tr>
                                <td class="text-mono">#${item.found_item_id}</td>
                                <td><strong>${escapeHtml(item.item_name)}</strong>${item.description ? `<div class="table-subtext">${escapeHtml(item.description)}</div>` : ""}</td>
                                <td>${escapeHtml(item.found_location)}</td>
                                <td>${escapeHtml(item.found_date)}</td>
                                <td><span class="status-badge status-${escapeHtml(item.status.toLowerCase())}">${escapeHtml(item.status)}</span></td>
                                <td class="text-muted text-xs">${escapeHtml(item.created_at)}</td>
                                <td>${item.status === "AVAILABLE"
                                    ? `<button type="button" class="btn btn-danger-subtle btn-sm gh-dash-remove-found" data-id="${item.found_item_id}">Remove</button>`
                                    : '<span class="text-muted text-xs">Archived</span>'}</td>
                            </tr>`).join("")
                        : '<tr><td colspan="7" class="table-empty">No found items currently cataloged in the department.</td></tr>';

                    foundTbody.querySelectorAll(".gh-dash-remove-found").forEach((btn) => {
                        btn.addEventListener("click", () => {
                            const id = Number(btn.getAttribute("data-id"));
                            if (!confirm(`Remove found item #${id}?`)) return;
                            state.foundItems = state.foundItems.filter((f) => f.found_item_id !== id);
                            saveState(state);
                            pushFlash(`Found item #${id} removed.`, "success");
                            window.location.reload();
                        });
                    });
                }
            }
        }

        const usersTbody = document.querySelector("#usersTable tbody");
        if (usersTbody) {
            usersTbody.innerHTML = userScope.map((u) => {
                const totalReports = state.lostItems.filter((l) => l.user_id === u.user_id).length;
                return `
                    <tr>
                        <td class="text-mono">#${u.user_id}</td>
                        <td><strong>${escapeHtml(u.name)}</strong></td>
                        <td class="text-mono">${escapeHtml(u.email)}</td>
                        <td><span class="role-badge role-${escapeHtml(u.role.toLowerCase())}">${escapeHtml(u.role.toUpperCase())}</span></td>
                        <td><span class="badge badge-info">${totalReports} reports</span></td>
                        <td class="text-muted text-xs">${escapeHtml(u.created_at || "—")}</td>
                    </tr>`;
            }).join("");
        }

        const notifsTbody = document.querySelector("#notificationsTable tbody");
        if (notifsTbody) {
            notifsTbody.innerHTML = notifScope.length
                ? notifScope.map((n) => {
                    const owner = state.users.find((u) => u.user_id === n.user_id) || { name: "User", email: "" };
                    return `
                        <tr>
                            <td class="text-mono">#${n.notification_id}</td>
                            <td><strong>${escapeHtml(owner.name)}</strong><div class="table-subtext">${escapeHtml(owner.email)}</div></td>
                            <td>${escapeHtml(n.message)}</td>
                            <td>${n.is_read === 1 ? '<span class="badge badge-neutral">READ</span>' : '<span class="badge badge-danger">UNREAD</span>'}</td>
                            <td class="text-muted text-xs">${escapeHtml(n.created_at)}</td>
                        </tr>`;
                }).join("")
                : '<tr><td colspan="5" class="table-empty">No notification history recorded for your account.</td></tr>';
        }

        const dbTabDiv = document.getElementById("db-tab");
        if (dbTabDiv && !isAdmin) {
            dbTabDiv.style.display = "none";
        }
    }

    function renderDashboardCharts(ag) {
        let currentType = "doughnut";
        let catChart = null;
        let hotChart = null;

        function buildCategoryChart() {
            const ctx = document.getElementById("categoryChart");
            if (!ctx || typeof Chart === "undefined") return;
            const existing = Chart.getChart(ctx);
            if (existing) existing.destroy();

            const labels = ag.category_distribution.map((c) => c.category);
            const vals = ag.category_distribution.map((c) => c.count);
            const colors = ag.category_distribution.map((_, i) => CHART_PALETTE[i % CHART_PALETTE.length]);
            const isDoughnut = currentType === "doughnut";
            const isBar = currentType === "bar";

            catChart = new Chart(ctx, {
                type: currentType,
                data: {
                    labels: labels,
                    datasets: [{
                        label: "Lost Items",
                        data: vals,
                        backgroundColor: colors,
                        borderColor: "#ffffff",
                        borderWidth: isBar ? 0 : 2,
                        borderRadius: isBar ? 4 : 0,
                        hoverOffset: isBar ? 0 : 8
                    }]
                },
                options: {
                    responsive: true,
                    maintainAspectRatio: false,
                    animation: { duration: 900, easing: "easeOutQuart" },
                    layout: { padding: isDoughnut ? 8 : 4 },
                    plugins: {
                        legend: { display: false },
                        tooltip: {
                            backgroundColor: "rgba(255, 255, 255, 0.94)",
                            titleColor: "#0F172A",
                            bodyColor: "#334155",
                            borderColor: "rgba(203, 213, 225, 0.8)",
                            borderWidth: 1,
                            padding: 10,
                            cornerRadius: 6
                        }
                    },
                    cutout: isDoughnut ? "68%" : 0,
                    scales: isBar ? {
                        y: { beginAtZero: true, ticks: { precision: 0, font: { size: 11 } }, grid: { color: "rgba(148, 163, 184, 0.22)" } },
                        x: { ticks: { font: { size: 11 } }, grid: { display: false } }
                    } : {}
                }
            });
        }

        function buildHotspotsChart() {
            const ctx = document.getElementById("hotspotsChart");
            if (!ctx || typeof Chart === "undefined") return;
            const existing = Chart.getChart(ctx);
            if (existing) existing.destroy();

            hotChart = new Chart(ctx, {
                type: "bar",
                data: {
                    labels: ag.location_hotspots.map((h) => h.location),
                    datasets: [{
                        label: "Reported Incidents",
                        data: ag.location_hotspots.map((h) => h.count),
                        backgroundColor: "rgba(15, 23, 42, 0.82)",
                        borderColor: "#FFFFFF",
                        borderWidth: 1,
                        hoverBackgroundColor: "#0F172A",
                        borderRadius: 4,
                        borderSkipped: false
                    }]
                },
                options: {
                    indexAxis: "y",
                    responsive: true,
                    maintainAspectRatio: false,
                    animation: { duration: 800, easing: "easeOutQuart" },
                    plugins: { legend: { display: false } },
                    scales: {
                        x: { beginAtZero: true, ticks: { precision: 0, font: { size: 10 } }, grid: { color: "rgba(148, 163, 184, 0.22)" } },
                        y: {
                            ticks: {
                                font: { size: 10.5 },
                                callback: function (val) {
                                    const lbl = this.getLabelForValue(val);
                                    return lbl.length > 17 ? lbl.substring(0, 15) + ".." : lbl;
                                }
                            },
                            grid: { display: false }
                        }
                    }
                }
            });
        }

        window.changeCategoryChartType = function (type) {
            currentType = type;
            document.querySelectorAll(".chart-type-btn").forEach((btn) => btn.classList.remove("active"));
            let targetBtnId = "btnChart" + type.charAt(0).toUpperCase() + type.slice(1);
            if (type === "polarArea") targetBtnId = "btnChartPolarArea";
            const targetBtn = document.getElementById(targetBtnId);
            if (targetBtn) targetBtn.classList.add("active");
            const centerStats = document.getElementById("chartCenterStats");
            if (centerStats) centerStats.style.opacity = type === "doughnut" ? "1" : "0";
            if (catChart) catChart.destroy();
            buildCategoryChart();
        };

        function waitForChart() {
            if (typeof Chart !== "undefined") {
                buildCategoryChart();
                buildHotspotsChart();
            } else {
                setTimeout(waitForChart, 80);
            }
        }
        waitForChart();
    }

    function initBrowsePage(state, currentUser) {
        if (!currentUser) {
            pushFlash("Please sign in to access this page.", "error");
            window.location.href = "login.html";
            return;
        }
        const isAdmin = currentUser.role === "admin";
        const items = isAdmin
            ? state.foundItems.filter((i) => i.status === "AVAILABLE")
            : state.foundItems.filter((i) => i.user_id === currentUser.user_id && i.status === "AVAILABLE");

        const subtitle = document.querySelector(".page-header .page-subtitle");
        if (subtitle) {
            subtitle.textContent = isAdmin
                ? "Recently recovered campus belongings stored at the Lost & Found desk."
                : "Found items reported under your personal account.";
        }
        const topBtn = document.querySelector(".page-header a.btn-primary");
        if (topBtn) {
            topBtn.lastChild.textContent = isAdmin ? " Register Found Item" : " Report Lost Item";
        }
        const cardTitle = document.querySelector(".card-header .card-title");
        if (cardTitle) {
            cardTitle.textContent = isAdmin ? "Campus Recovered Items" : "My Reported Found Items";
        }
        const countBadge = document.querySelector(".card-header .badge");
        if (countBadge) {
            countBadge.textContent = `${items.length} Items Available`;
        }

        const tbody = document.querySelector(".app-table tbody");
        if (tbody) {
            tbody.innerHTML = items.length
                ? items.map((item) => `
                    <tr>
                        <td class="text-mono">#${item.found_item_id}</td>
                        <td><strong>${escapeHtml(item.item_name)}</strong></td>
                        <td class="text-muted">${escapeHtml(item.description || "—")}</td>
                        <td>${escapeHtml(item.found_location || "—")}</td>
                        <td>${escapeHtml(item.found_date || "—")}</td>
                        <td><span class="status-badge status-${escapeHtml(item.status.toLowerCase())}">${escapeHtml(item.status)}</span></td>
                        <td>
                            <button type="button" class="btn btn-delete btn-sm" data-id="${item.found_item_id}" data-name="${escapeHtml(item.item_name)}" onclick="openRemoveModal(this)">
                                Remove
                            </button>
                        </td>
                    </tr>`).join("")
                : `<tr><td colspan="7" class="table-empty">${isAdmin ? "No found items currently in the department." : "No found items reported by your account."}</td></tr>`;
        }

        let pendingRemoveId = null;
        window.openRemoveModal = function (btnOrId, itemName) {
            const modal = document.getElementById("removeConfirmModal");
            const modalText = document.getElementById("removeModalText");
            let id = btnOrId;
            let name = itemName;
            if (typeof btnOrId === "object" && btnOrId !== null) {
                id = Number(btnOrId.dataset.id);
                name = btnOrId.dataset.name;
            }
            pendingRemoveId = Number(id);
            if (modalText) {
                modalText.textContent = name ? `Are you sure you want to remove "${name}"?` : "Are you sure you want to remove this found item?";
            }
            if (modal) modal.style.display = "flex";
        };

        const removeForm = document.getElementById("removeForm");
        if (removeForm) {
            removeForm.addEventListener("submit", (e) => {
                e.preventDefault();
                if (!pendingRemoveId) return;
                const item = state.foundItems.find((f) => f.found_item_id === pendingRemoveId);
                if (!item || (!isAdmin && item.user_id !== currentUser.user_id)) {
                    pushFlash("Unauthorized: You can only remove items you reported.", "error");
                } else {
                    state.foundItems = state.foundItems.filter((f) => f.found_item_id !== pendingRemoveId);
                    saveState(state);
                    pushFlash(`Found item '${item.item_name}' was removed successfully.`, "success");
                }
                window.location.reload();
            });
        }
    }

    function initReportPage(state, currentUser) {
        if (!currentUser) {
            pushFlash("Please sign in to access this page.", "error");
            window.location.href = "login.html";
            return;
        }
        const isAdmin = currentUser.role === "admin";
        const pageTitle = document.getElementById("pageTitleText");
        const pageSubtitle = document.getElementById("pageSubtitleText");
        const reportTypeInput = document.getElementById("reportTypeInput");
        const categoryGroup = document.getElementById("categoryGroup");
        const locationLabel = document.getElementById("locationLabel");
        const locationHint = document.getElementById("locationHint");
        const dateLabel = document.getElementById("dateLabel");
        const submitBtnText = document.getElementById("submitBtnText");
        const headerActions = document.querySelector(".page-header .header-actions");
        const cancelLink = document.querySelector("#reportForm .form-actions a.btn-secondary");

        if (isAdmin) {
            document.title = "Register Found Item | University Lost & Found";
            if (pageTitle) pageTitle.textContent = "Turn In / Register Found Item";
            if (pageSubtitle) pageSubtitle.textContent = "Catalog an article recovered on campus to store it at the department desk.";
            if (reportTypeInput) reportTypeInput.value = "found";
            if (categoryGroup) categoryGroup.style.display = "none";
            if (locationLabel) locationLabel.innerHTML = 'Found Location <span class="required">*</span>';
            if (locationHint) locationHint.textContent = "Exact room, lab, or zone where item was discovered.";
            if (dateLabel) dateLabel.innerHTML = 'Found Date <span class="required">*</span>';
            if (submitBtnText) submitBtnText.textContent = "Register Found Item";
            if (cancelLink) cancelLink.setAttribute("href", "admin.html");
            if (headerActions) {
                headerActions.innerHTML = `
                    <a href="browse.html" class="btn btn-secondary btn-sm">Browse Found Items</a>
                    <a href="admin.html" class="btn btn-secondary btn-sm">Admin Console</a>`;
            }
        }

        const form = document.getElementById("reportForm");
        if (!form) return;

        form.addEventListener("submit", (e) => {
            e.preventDefault();
            const itemName = document.getElementById("item_name").value.trim();
            const description = document.getElementById("description").value.trim();
            const location = document.getElementById("lost_location").value.trim();
            const dateVal = document.getElementById("lost_date").value.trim();

            if (!itemName || !location || !dateVal) {
                renderFlashBanner([{ message: "Please fill in all required fields.", category: "error" }]);
                return;
            }

            if (isAdmin) {
                state.foundItems.unshift({
                    found_item_id: state.nextIds.found++,
                    user_id: currentUser.user_id,
                    item_name: itemName,
                    description: description,
                    found_location: location,
                    found_date: dateVal,
                    status: "AVAILABLE",
                    created_at: nowTimestamp()
                });
                saveState(state);
                pushFlash(`Thank you! Found item '${itemName}' was recorded successfully.`, "success");
                window.location.href = "browse.html";
            } else {
                const catEl = document.getElementById("category");
                const category = catEl ? catEl.value : "General";
                state.lostItems.unshift({
                    lost_item_id: state.nextIds.lost++,
                    user_id: currentUser.user_id,
                    item_name: itemName,
                    category: category,
                    description: description,
                    lost_location: location,
                    lost_date: dateVal,
                    status: "SEARCHING",
                    created_at: nowTimestamp()
                });
                saveState(state);
                pushFlash(`Your lost item report for '${itemName}' has been submitted successfully.`, "success");
                window.location.href = "my_reports.html";
            }
        });
    }

    function initMyReportsPage(state, currentUser) {
        if (!currentUser) {
            pushFlash("Please sign in to access this page.", "error");
            window.location.href = "login.html";
            return;
        }
        if (currentUser.role === "admin") {
            window.location.href = "admin.html";
            return;
        }

        const reports = state.lostItems.filter((i) => i.user_id === currentUser.user_id);
        const badge = document.querySelector(".card-header .badge");
        if (badge) badge.textContent = `${reports.length} Total Reports`;

        const tbody = document.querySelector(".app-table tbody");
        if (tbody) {
            tbody.innerHTML = reports.length
                ? reports.map((item) => `
                    <tr>
                        <td class="text-mono">#${item.lost_item_id}</td>
                        <td><strong>${escapeHtml(item.item_name)}</strong>${item.description ? `<div class="table-subtext">${escapeHtml(item.description)}</div>` : ""}</td>
                        <td>${escapeHtml(item.category || "General")}</td>
                        <td>${escapeHtml(item.lost_location)}</td>
                        <td>${escapeHtml(item.lost_date)}</td>
                        <td><span class="status-badge status-${escapeHtml(item.status.toLowerCase())}">${escapeHtml(item.status)}</span></td>
                        <td class="text-muted text-sm">${escapeHtml(item.created_at)}</td>
                    </tr>`).join("")
                : '<tr><td colspan="7" class="table-empty">No lost item reports found. Click "Report Lost Item" to create one.</td></tr>';
        }
    }

    function initNotificationsPage(state, currentUser) {
        if (!currentUser) {
            pushFlash("Please sign in to access this page.", "error");
            window.location.href = "login.html";
            return;
        }
        const list = state.notifications.filter((n) => n.user_id === currentUser.user_id);
        // Mark as read on view just like Flask backend
        state.notifications.forEach((n) => {
            if (n.user_id === currentUser.user_id) n.is_read = 1;
        });
        saveState(state);

        const badge = document.querySelector(".card-header .badge");
        if (badge) badge.textContent = `${list.length} Messages`;

        const wrap = document.querySelector(".notifications-list");
        if (wrap) {
            wrap.innerHTML = list.length
                ? list.map((note) => `
                    <div class="notification-item">
                        <div class="notification-icon-box">
                            <svg class="svg-notif" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                                <path d="M18 8A6 6 0 0 0 6 8c0 7-3 9-3 9h18s-3-2-3-9"/>
                                <path d="M13.73 21a2 2 0 0 1-3.46 0"/>
                            </svg>
                        </div>
                        <div class="notification-body">
                            <p class="notification-message">${escapeHtml(note.message)}</p>
                            <span class="notification-time">${escapeHtml(note.created_at)}</span>
                        </div>
                    </div>`).join("")
                : '<div class="table-empty" style="padding: 32px 16px;">No notifications in your inbox.</div>';
        }
    }

    function initAdminPage(state, currentUser) {
        if (!currentUser || currentUser.role !== "admin") {
            window.location.href = "admin_login.html";
            return;
        }

        const logoutBtn = document.querySelector('.page-header a[href="#logout"]');
        if (logoutBtn) {
            logoutBtn.addEventListener("click", (e) => {
                e.preventDefault();
                logoutUser();
            });
        }

        const cards = document.querySelectorAll("main.main-wrapper .container > .card");
        if (cards[0]) {
            const countBadge = cards[0].querySelector(".card-header .badge");
            if (countBadge) countBadge.textContent = `${state.lostItems.length} Reports Total`;

            const tbody = cards[0].querySelector("tbody");
            if (tbody) {
                tbody.innerHTML = state.lostItems.length
                    ? state.lostItems.map((item) => {
                        const owner = state.users.find((u) => u.user_id === item.user_id) || { name: "Unknown", email: "" };
                        const actionCell = item.status === "SEARCHING"
                            ? `<button type="button" class="btn btn-action btn-sm gh-mark-found-btn" data-id="${item.lost_item_id}">Mark as Found</button>`
                            : '<span class="text-muted text-sm">Resolved</span>';
                        return `
                            <tr>
                                <td class="text-mono">#${item.lost_item_id}</td>
                                <td><strong>${escapeHtml(item.item_name)}</strong>${item.description ? `<div class="table-subtext">${escapeHtml(item.description)}</div>` : ""}</td>
                                <td><span class="user-chip">${escapeHtml(owner.name)}</span><div class="table-subtext">${escapeHtml(owner.email)}</div></td>
                                <td>${escapeHtml(item.category || "General")}</td>
                                <td>${escapeHtml(item.lost_location)}</td>
                                <td>${escapeHtml(item.lost_date)}</td>
                                <td><span class="status-badge status-${escapeHtml(item.status.toLowerCase())}">${escapeHtml(item.status)}</span></td>
                                <td>${actionCell}</td>
                            </tr>`;
                    }).join("")
                    : '<tr><td colspan="8" class="table-empty">No lost item reports recorded.</td></tr>';

                tbody.querySelectorAll(".gh-mark-found-btn").forEach((btn) => {
                    btn.addEventListener("click", () => {
                        const id = Number(btn.getAttribute("data-id"));
                        const item = state.lostItems.find((i) => i.lost_item_id === id);
                        if (!item) return;
                        item.status = "FOUND";
                        state.notifications.unshift({
                            notification_id: state.nextIds.notification++,
                            user_id: item.user_id,
                            message: `Your ${item.item_name} has been found. Please visit the Lost & Found Department.`,
                            is_read: 0,
                            created_at: nowTimestamp()
                        });
                        saveState(state);
                        pushFlash("Item has been marked as found and the student has been notified.", "success");
                        window.location.reload();
                    });
                });
            }
        }

        if (cards[1]) {
            const countBadge = cards[1].querySelector(".card-header .badge");
            if (countBadge) countBadge.textContent = `${state.users.length} Users Total`;

            const tbody = cards[1].querySelector("tbody");
            if (tbody) {
                tbody.innerHTML = state.users.map((u) => {
                    const totalReports = state.lostItems.filter((l) => l.user_id === u.user_id).length;
                    return `
                        <tr>
                            <td class="text-mono">#${u.user_id}</td>
                            <td><strong>${escapeHtml(u.name)}</strong></td>
                            <td class="text-mono">${escapeHtml(u.email)}</td>
                            <td><span class="role-badge role-${escapeHtml(u.role.toLowerCase())}">${escapeHtml(u.role.toUpperCase())}</span></td>
                            <td><span class="badge badge-info">${totalReports} reports</span></td>
                            <td class="text-muted text-xs">${escapeHtml(u.created_at || "—")}</td>
                        </tr>`;
                }).join("");
            }
        }
    }

    document.addEventListener("DOMContentLoaded", () => {
        const state = loadState();
        const currentUser = getCurrentUser(state);
        const pageName = getPageName();

        updateNavbar(state, currentUser, pageName);
        renderFlashBanner(consumeFlashes());

        if (pageName === "index.html") {
            initLandingPage(state, currentUser);
        } else if (pageName === "login.html") {
            initLoginPage(state, currentUser);
        } else if (pageName === "register.html") {
            initRegisterPage(state, currentUser);
        } else if (pageName === "admin_login.html") {
            initAdminLoginPage(state, currentUser);
        } else if (pageName === "dashboard.html") {
            initDashboardPage(state, currentUser);
        } else if (pageName === "browse.html") {
            initBrowsePage(state, currentUser);
        } else if (pageName === "report.html") {
            initReportPage(state, currentUser);
        } else if (pageName === "my_reports.html") {
            initMyReportsPage(state, currentUser);
        } else if (pageName === "notifications.html") {
            initNotificationsPage(state, currentUser);
        } else if (pageName === "admin.html") {
            initAdminPage(state, currentUser);
        }
    });
})();
