# Websocket Support in Gateway Server

## Disconnect Reasons (to be implemented!)

A. Browser disconnects
    1. Gateway detects the browser disconnect.
    2. Gateway stops forwarding browser messages.
    3. Gateway closes the upstream connection.
    4. Both forwarding tasks are cancelled and awaited.

B. Backend disconnects
    1. Gateway detects the upstream disconnect.
    2. Gateway stops forwarding backend messages.
    3. Gateway closes the browser connection, propagating the upstream close code and reason where possible.
    4. Both forwarding tasks are cancelled and awaited.

C. An error occurs
    1. Gateway records the failure.
    2. Gateway closes the other connection with an appropriate error code, where possible.
    3. Both forwarding tasks are stopped.
    4. All resources are released.

D. Gateway shuts down
    1. Gateway stops accepting new connections.
    2. Gateway closes active browser connections with a going-away indication (1001).
    3. Gateway closes their upstream connections.
    4. It waits for connection handlers and forwarding tasks to finish within the shutdown grace period.


## CLOSE CODES:

1000	Normal closure	    Intentional, successful closure
1001	Going away	        Gateway shutting down
1002	Protocol error	    Invalid WebSocket protocol interaction
1008	Policy violation	Connection rejected by policy
1011	Internal error	    Unexpected gateway failure
1012	Service restart	    Upstream service restarting

Reserved codes (1004, 1005, 1006, 1015):
The application can read these from a close event,
but one cannot manually pass them into ws.close()

1000	Normal Closure	        The connection fulfilled its purpose and closed cleanly.
1001	Going Away	            The server is shutting down, or the client navigated away from the page.
1002	Protocol Error	        An endpoint received a malformed frame or a protocol violation occurred.
1003	Unsupported Data	    An endpoint received a data type it cannot process (e.g., binary data when expecting text).
1005	No Status Received	    Reserved. No status code was provided in the close frame.
1006	Abnormal Closure	    Reserved. The connection dropped unexpectedly (e.g., network loss, TCP reset) without a close frame.
1007	Invalid Payload Data	Received data did not match the message type (e.g., invalid UTF-8 inside a text frame).
1008	Policy Violation	    A generic code used when a message violates server/client policy and no other code applies.
1009	Message Too Big	        An endpoint received a message that exceeds its size limit.
1010	Mandatory Extension	    The client closed the connection because the server failed to negotiate a required extension.
1011	Internal Error	        The server encountered an unexpected condition that prevented it from fulfilling the request.
1012	Service Restart	        The server is restarting (clients should generally reconnect).
1013	Try Again Later	        Temporary server overload or condition prevented processing (clients should retry later).
1014	Bad Gateway	            A server acting as a gateway or proxy received an invalid upstream response.
1015	TLS Handshake Reserved  The connection failed because the TLS handshake could not be completed.
