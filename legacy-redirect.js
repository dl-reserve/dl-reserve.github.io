(function () {
    var DEFAULT_URL = "https://raminsharifian.github.io/";
    var url;

    try {
        url = localStorage.getItem("cached_redirect_url") || DEFAULT_URL;
    } catch (_) {
        url = DEFAULT_URL;
    }

    // Fallback for old IE
    if (/MSIE|Trident/.test(navigator.userAgent)) {
        document.write(
            '<meta http-equiv="refresh" content="0;url=' + url + '">'
        );
    } else {
        window.location.href = url;
    }
})();
