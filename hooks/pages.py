"""Keep root-relative content links under the configured deployment path."""

import re
from urllib.parse import urlsplit


def on_page_content(html, config, **kwargs):
    base_path = urlsplit(config.site_url).path.rstrip("/")
    if not base_path:
        return html

    return re.sub(
        r'\b(href|src)=([\"\'])/(?!/)',
        lambda match: f"{match[1]}={match[2]}{base_path}/",
        html,
    )
