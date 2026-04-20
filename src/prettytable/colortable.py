from __future__ import annotations

from .prettytable import PrettyTable

TYPE_CHECKING = False
if TYPE_CHECKING:
    from collections.abc import Sequence
    from typing import ClassVar, Final

try:
    from colorama import init

    init()
except ImportError:
    pass


RESET_CODE: Final = "\x1b[0m"


class Theme:
    default_color: Final[str]
    vertical_char: Final[str]
    vertical_color: Final[str]
    horizontal_char: Final[str]
    horizontal_color: Final[str]
    junction_char: Final[str]
    junction_color: Final[str]
    header_color: Final[str]

    def __init__(
        self,
        default_color: str = "",
        vertical_char: str = "|",
        vertical_color: str = "",
        horizontal_char: str = "-",
        horizontal_color: str = "",
        junction_char: str = "+",
        junction_color: str = "",
        header_color: str = "",
    ) -> None:
        self.default_color = Theme.format_code(default_color)
        self.vertical_char = vertical_char
        self.vertical_color = Theme.format_code(vertical_color)
        self.horizontal_char = horizontal_char
        self.horizontal_color = Theme.format_code(horizontal_color)
        self.junction_char = junction_char
        self.junction_color = Theme.format_code(junction_color)
        self.header_color = Theme.format_code(header_color)

    @staticmethod
    def format_code(s: str) -> str:
        """Takes string and intelligently puts it into an ANSI escape sequence"""
        if s.strip() == "":
            return ""
        elif s.startswith("\x1b["):
            return s
        else:
            return f"\x1b[{s}m"


class Themes:
    DEFAULT: ClassVar[Theme] = Theme()
    DYSLEXIA_FRIENDLY: ClassVar[Theme] = Theme(
        default_color="38;5;223",
        vertical_color="38;5;22",
        horizontal_color="38;5;22",
        junction_color="38;5;58",
        header_color="38;5;215",
    )
    EARTH: ClassVar[Theme] = Theme(
        default_color="33",
        vertical_color="38;5;94",
        horizontal_color="38;5;22",
        junction_color="38;5;130",
        header_color="38;5;166",
    )
    GLARE_REDUCTION: ClassVar[Theme] = Theme(
        default_color="38;5;252",
        vertical_color="38;5;240",
        horizontal_color="38;5;240",
        junction_color="38;5;246",
        header_color="38;5;255",
    )
    HIGH_CONTRAST: ClassVar[Theme] = Theme(
        default_color="97",
        vertical_color="91",
        horizontal_color="94",
        junction_color="93",
        header_color="93",
    )
    LAVENDER: ClassVar[Theme] = Theme(
        default_color="38;5;183",
        vertical_color="35",
        horizontal_color="38;5;147",
        junction_color="38;5;219",
        header_color="38;5;141",
    )
    OCEAN: ClassVar[Theme] = Theme(
        default_color="96",
        vertical_color="34",
        horizontal_color="34",
        junction_color="36",
        header_color="1;36",
    )
    OCEAN_DEEP: ClassVar[Theme] = Theme(
        default_color="96",
        vertical_color="34",
        horizontal_color="36",
        junction_color="94",
        header_color="1;94",
    )
    PASTEL: ClassVar[Theme] = Theme(
        default_color="38;5;223",
        vertical_color="38;5;152",
        horizontal_color="38;5;187",
        junction_color="38;5;157",
        header_color="38;5;216",
    )


class ColorTable(PrettyTable):
    def __init__(self, field_names: Sequence[str] | None = None, **kwargs) -> None:
        super().__init__(field_names=field_names, **kwargs)
        # TODO: Validate option

        self.theme = kwargs.get("theme") or Themes.DEFAULT

    @property
    def theme(self) -> Theme:
        return self._theme

    @theme.setter
    def theme(self, value: Theme) -> None:
        self._theme = value
        self.update_theme()

    def update_theme(self) -> None:
        theme = self._theme

        self._vertical_char = (
            theme.vertical_color
            + theme.vertical_char
            + RESET_CODE
            + theme.default_color
        )

        self._horizontal_char = (
            theme.horizontal_color
            + theme.horizontal_char
            + RESET_CODE
            + theme.default_color
        )

        # Build junction char: apply junction color, then restore to default
        self._junction_char = (
            theme.junction_color
            + theme.junction_char
            + theme.default_color
            + RESET_CODE
        )

    def _get_header_color(self) -> str:
        """Return the effective header color, falling back to default_color."""
        theme = self._theme
        return theme.header_color if theme.header_color else theme.default_color

    def _stringify_header(self, options) -> str:
        header_color = self._get_header_color()
        result = super()._stringify_header(options)
        if header_color:
            return header_color + result + RESET_CODE + self._theme.default_color
        return result

    def get_string(self, **kwargs) -> str:
        return super().get_string(**kwargs) + RESET_CODE
