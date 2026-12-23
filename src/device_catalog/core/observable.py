from collections.abc import Callable


class Observable[T]:
    def __init__(self, initial_value: T) -> None:
        self._value = initial_value
        self._observers: list[Callable[[T], None]] = []

    @property
    def value(self) -> T:
        return self._value

    @value.setter
    def value(self, value: T) -> None:
        self._value = value
        for observer in list(self._observers):
            if observer in self._observers:
                observer(value)

    def subscribe(
        self,
        callback: Callable[[T], None],
        notify_immediately: bool = False,
    ) -> None:
        if callback not in self._observers:
            self._observers.append(callback)
            if notify_immediately:
                callback(self.value)

    def unsubscribe(self, callback: Callable[[T], None]) -> None:
        if callback not in self._observers:
            return
        self._observers.remove(callback)
