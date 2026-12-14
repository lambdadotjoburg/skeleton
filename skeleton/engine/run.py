from typing import Any, Callable, Coroutine

# callbacks:
type Callback = Callable[..., None]
type Operation = Coroutine[Any, Any, int]
type ErrorHandler = Callable[[Exception], int]

def run(
    operation: Coroutine[Any, Any, int],
    *,
    on_interrupt: Callback | None = None,
    on_error: ErrorHandler | None = None,
) -> int:

        import asyncio
    
        try:            
            return asyncio.run(operation)
    
        except KeyboardInterrupt:

            if on_interrupt is not None:
                on_interrupt()
            return 130
    
        except (OSError, ValueError, KeyError) as error:

            if on_error is not None:
                return on_error(error)
            raise