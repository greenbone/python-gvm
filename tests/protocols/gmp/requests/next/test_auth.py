# SPDX-FileCopyrightText: 2026 Greenbone AG
#
# SPDX-License-Identifier: GPL-3.0-or-later

import unittest

from gvm.errors import RequiredArgument
from gvm.protocols.core import Request
from gvm.protocols.gmp.requests.next import Authentication
from gvm.xml import parse_xml


class AuthenticationTestCase(unittest.TestCase):
    def test_authenticate(self) -> None:
        for request_token in (False, True):
            with self.subTest(request_token=request_token):
                request = Authentication.authenticate(
                    "admin", "password", request_token=request_token
                )
                self.assertIsInstance(request, Request)
                attr = b' token="1"' if request_token else b""
                self.assertEqual(
                    bytes(request),
                    b"<authenticate" + attr + b"><credentials>"
                    b"<username>admin</username><password>password</password>"
                    b"</credentials></authenticate>",
                )

    def test_authenticate_missing_credentials(self) -> None:
        for username, password, argument in (
            (None, "password", "username"),
            ("", "password", "username"),
            ("admin", None, "password"),
            ("admin", "", "password"),
        ):
            with self.subTest(username=username, password=password):
                with self.assertRaises(RequiredArgument) as error:
                    Authentication.authenticate(
                        username, password, request_token=True
                    )
                self.assertEqual(error.exception.argument, argument)

    def test_authenticate_with_token(self) -> None:
        self.assertEqual(
            bytes(Authentication.authenticate_with_token("access")),
            b"<authenticate><credentials><token>access</token>"
            b"</credentials></authenticate>",
        )

    def test_authenticate_with_token_missing_token(self) -> None:
        for token in (None, ""):
            with self.subTest(token=token):
                with self.assertRaises(RequiredArgument) as error:
                    Authentication.authenticate_with_token(token)
                self.assertEqual(error.exception.argument, "access_token")

    def test_refresh_token(self) -> None:
        self.assertEqual(
            bytes(Authentication.refresh_token("access", "refresh")),
            b"<refresh_token><token>access</token>"
            b"<refresh_token>refresh</refresh_token></refresh_token>",
        )

    def test_refresh_token_renew(self) -> None:
        for renew, attribute in (
            (None, b""),
            (False, b' renew="0"'),
            (True, b' renew="1"'),
        ):
            with self.subTest(renew=renew):
                request = Authentication.refresh_token(
                    "access", "refresh", renew=renew
                )
                self.assertEqual(
                    bytes(request),
                    b"<refresh_token" + attribute + b"><token>access</token>"
                    b"<refresh_token>refresh</refresh_token></refresh_token>",
                )

    def test_refresh_token_missing_tokens(self) -> None:
        for access, refresh, argument in (
            (None, "refresh", "access_token"),
            ("", "refresh", "access_token"),
            ("access", None, "refresh_token"),
            ("access", "", "refresh_token"),
        ):
            with self.subTest(access=access, refresh=refresh):
                with self.assertRaises(RequiredArgument) as error:
                    Authentication.refresh_token(access, refresh)
                self.assertEqual(error.exception.argument, argument)

    def test_logout(self) -> None:
        self.assertEqual(bytes(Authentication.logout()), b"<logout/>")

    def test_token_logout(self) -> None:
        self.assertEqual(
            bytes(
                Authentication.logout(
                    access_token="access", refresh_token="refresh"
                )
            ),
            b'<logout token="1"><token>access</token>'
            b"<refresh_token>refresh</refresh_token></logout>",
        )

    def test_logout_missing_tokens(self) -> None:
        for access, refresh, argument in (
            (None, "refresh", "access_token"),
            ("", "refresh", "access_token"),
            ("access", None, "refresh_token"),
            ("access", "", "refresh_token"),
            ("", "", "access_token"),
        ):
            with self.subTest(access=access, refresh=refresh):
                with self.assertRaises(RequiredArgument) as error:
                    Authentication.logout(
                        access_token=access, refresh_token=refresh
                    )
                self.assertEqual(error.exception.argument, argument)

    def test_xml_escaping(self) -> None:
        value = '<tag attr="value">&'
        for request, paths in (
            (
                Authentication.authenticate(value, value, request_token=True),
                ("credentials/username", "credentials/password"),
            ),
            (
                Authentication.authenticate_with_token(value),
                ("credentials/token",),
            ),
            (
                Authentication.refresh_token(value, value),
                ("token", "refresh_token"),
            ),
            (
                Authentication.logout(access_token=value, refresh_token=value),
                ("token", "refresh_token"),
            ),
        ):
            with self.subTest(request=bytes(request)):
                root = parse_xml(bytes(request))
                for path in paths:
                    self.assertEqual(root.findtext(path), value)

    def test_inherited_authentication_commands(self) -> None:
        self.assertEqual(
            bytes(Authentication.describe_auth()), b"<describe_auth/>"
        )
        self.assertEqual(
            bytes(Authentication.modify_auth("group", {"key": "value"})),
            b'<modify_auth><group name="group"><auth_conf_setting>'
            b"<key>key</key><value>value</value></auth_conf_setting>"
            b"</group></modify_auth>",
        )
