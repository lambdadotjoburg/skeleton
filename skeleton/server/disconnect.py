from dataclasses import dataclass

# Received code	    Meaning	                Transmitted code	Reason
# 1004	            Reserved	            1002	            Protocol error
# 1005	            No status received	    1000	            Normal closure without a supplied status
# 1006	            Abnormal closure	    1011	            Unexpected connection failure
# 1015	            TLS handshake failure	1011	            Unexpected connection failure

RESERVED_CODES: dict[int, int] = {
    1004: 1002,
    1005: 1000,
    1006: 1011,
    1015: 1011,
}

def resolve_code(code: int) -> int:
    return RESERVED_CODES.get(code, code)

@dataclass(frozen=True, kw_only=True)
class Disconnect:

    code: int
    reason: str = ""
    
    # def resolve(self) -> Self:
    #     return RESERVED_CODES.get(
    #         self.code,
    #         self.code
    #     )