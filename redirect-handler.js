(function () {
    const FALLBACK_URL = "/fallback.html";
    const CONFIG_URL = "/redirect-config.json";
    const STORAGE_KEY = "cached_redirect_url";

    function redirect(url) {
        if (!url) {
            url = FALLBACK_URL;
        }

        // Save for fallback
        try {
            localStorage.setItem(STORAGE_KEY, url);
        } catch (_) {}

        window.location.replace(url);
    }

    function isOldIE() {
        return /MSIE|Trident/.test(navigator.userAgent);
    }

    // IE support
    if (isOldIE()) {
        document.write('<script src="legacy-redirect.js"></script>');
        return;
    }

    // Handle back/forward cache
    window.onpageshow = function (event) {
        if (event.persisted) {
            window.location.reload();
        }
    };

    if (typeof fetch !== "undefined" && typeof JSON !== "undefined") {
        fetch(CONFIG_URL + "?_=" + Date.now(), {
            cache: "no-store",
            headers: {
                Accept: "application/json",
            },
        })
            .then((res) => {
                if (!res.ok) throw new Error("Bad response");
                return res.json();
            })
            .then((data) => {
                if (data && data.url && data.url.startsWith("https://")) {
                    redirect(data.url);
                } else {
                    throw new Error("Invalid or missing URL in config");
                }
            })
            .catch((err) => {
                console.warn("Redirect fetch failed:", err);
                redirect(FALLBACK_URL);
            });
    } else {
        redirect(FALLBACK_URL);
    }
})();
