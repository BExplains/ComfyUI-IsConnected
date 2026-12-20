"""Generic optional-input presence check for ComfyUI. No dependencies."""


class _AnyType(str):
    """Allow the optional socket to accept any ComfyUI data type."""

    def __ne__(self, other):
        return False


class BExplainsIsConnected:
    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {},
            "optional": {"value": (_AnyType("*"),)},
        }

    RETURN_TYPES = ("BOOLEAN",)
    RETURN_NAMES = ("connected",)
    FUNCTION = "check"
    CATEGORY = "BExplains/Logic"
    DESCRIPTION = (
        "True when value is present; False when disconnected or None. "
        "False, zero, and empty containers count as present. "
        "Use with a lazy switch to skip a branch with missing inputs. "
        "Connected upstream nodes must execute to provide their value."
    )

    def check(self, value=None):
        return (value is not None,)


NODE_CLASS_MAPPINGS = {"BExplainsIsConnected": BExplainsIsConnected}
NODE_DISPLAY_NAME_MAPPINGS = {"BExplainsIsConnected": "BExplains IsConnected"}
