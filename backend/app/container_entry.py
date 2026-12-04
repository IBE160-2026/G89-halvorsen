"""Same-process saved-container launcher; install outbound denial before app import.

The trusted saved application needs only bind/listen/accepted connections. This
Python audit boundary prevents new socket/DNS outbound operations while allowing
buffered replies on connected TCP sockets; it is
not a namespace firewall or a sandbox for arbitrary native extensions.
"""
import socket
import sys

OUTBOUND_EVENTS = frozenset({
    "socket.connect", "socket.getaddrinfo", "socket.gethostbyname",
    "socket.gethostbyaddr", "socket.getnameinfo", "socket.sendto", "socket.sendmsg",
})


def install_network_boundary():
    def deny_outbound(event, arguments):
        if event == "socket.sendmsg" and len(arguments) == 2:
            stream, destination = arguments
            if (destination is None and isinstance(stream, socket.socket)
                    and stream.family in (socket.AF_INET, socket.AF_INET6)
                    and stream.type == socket.SOCK_STREAM):
                try:
                    stream.getpeername()
                except OSError:
                    pass
                else:
                    # asyncio drains buffered replies on accepted TCP sockets here.
                    # New connections still fail at socket.connect; datagrams and
                    # any explicitly addressed sendmsg remain denied below.
                    return
        if event in OUTBOUND_EVENTS:
            # Never include addresses, payload, environment or private paths.
            raise OSError("Outbound networking is unavailable in the saved demo.")
    sys.addaudithook(deny_outbound)


def main():
    install_network_boundary()
    from backend.app.main import main as serve
    return serve()


if __name__ == "__main__":
    raise SystemExit(main())
