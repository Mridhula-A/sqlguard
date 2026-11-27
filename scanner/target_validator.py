
import ipaddress
import socket
from urllib.parse import urlsplit


class TargetValidationError(ValueError):
    pass


def validate_lab_target(url):

    if not isinstance(url, str) or not url.strip():
        raise TargetValidationError("Enter a target URL.")

    parsed = urlsplit(url.strip())

    if parsed.scheme not in ("http", "https"):
        raise TargetValidationError(
            "Only HTTP and HTTPS URLs are supported."
        )

    if not parsed.hostname:
        raise TargetValidationError(
            "The URL must contain a hostname."
        )

    if parsed.username or parsed.password:
        raise TargetValidationError(
            "Credentials in URLs are not allowed."
        )

    hostname = parsed.hostname.lower()

    if hostname == "localhost":
        return True

    try:
        addresses = {
            item[4][0]
            for item in socket.getaddrinfo(
                hostname,
                parsed.port or (
                    443 if parsed.scheme == "https" else 80
                )
            )
        }

    except socket.gaierror as exc:
        raise TargetValidationError(
            f"Could not resolve hostname: {exc}"
        ) from exc

    if not addresses:
        raise TargetValidationError(
            "Hostname did not resolve."
        )

    for address in addresses:

        ip = ipaddress.ip_address(address)

        if not (ip.is_private or ip.is_loopback):
            raise TargetValidationError(
                "Only localhost/private lab targets are allowed."
            )

        if (
            ip.is_link_local
            or ip.is_multicast
            or ip.is_reserved
        ):
            raise TargetValidationError(
                "This IP address is not allowed."
            )

    return True
