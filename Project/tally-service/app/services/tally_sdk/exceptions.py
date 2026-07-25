class TallySDKError(Exception):
    """Base exception for all Tally SDK errors."""
    pass

class TallyConnectionError(TallySDKError):
    """Raised when the SDK fails to connect to the Tally connector proxy."""
    pass

class TallyInvalidResponseError(TallySDKError):
    """Raised when Tally returns malformed or non-parseable responses."""
    pass