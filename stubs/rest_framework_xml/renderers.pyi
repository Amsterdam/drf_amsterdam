from collections.abc import Mapping
from typing import Any

from rest_framework.renderers import BaseRenderer

class XMLRenderer(BaseRenderer):
    media_type: str
    format: str
    charset: str | None
    render_style: str
    def render(
        self, data: Any,
        accepted_media_type: str | None = ...,
        renderer_context: Mapping[str, Any] | None = ...,
    ) -> Any: ...
