# SPDX-FileCopyrightText: 2026 Greenbone AG
#
# SPDX-License-Identifier: GPL-3.0-or-later

from unittest.mock import patch

from gvm.errors import GvmResponseError, GvmServerError, RequiredArgument
from gvm.transforms import EtreeCheckCommandTransform, EtreeTransform

from ...gmpnext import GMPTestCase
from ...gmpv224.system.authentication import GmpAuthenticateTestMixin


class GMPAuthenticateTestCase(GmpAuthenticateTestMixin, GMPTestCase):
    def test_request_tokens(self):
        self.gmp.authenticate("foo", "bar", request_token=True)
        self.connection.send.has_been_called_with(
            b'<authenticate token="1"><credentials>'
            b"<username>foo</username><password>bar</password>"
            b"</credentials></authenticate>"
        )
        self.assertTrue(self.gmp.is_authenticated())

    def test_authenticate_with_token(self):
        self.assertFalse(self.gmp.is_authenticated())
        self.gmp.authenticate_with_token("access")
        self.connection.send.has_been_called_with(
            b"<authenticate><credentials><token>access</token>"
            b"</credentials></authenticate>"
        )
        self.assertTrue(self.gmp.is_authenticated())

    def test_authentication_failure_clears_state(self):
        for use_token in (False, True):
            with self.subTest(use_token=use_token):
                self.connection.read.return_value(
                    b'<authenticate_response status="200"/>'
                )
                self.gmp.authenticate("foo", "bar")
                self.connection.read.return_value(
                    b'<authenticate_response status="400"/>'
                )
                if use_token:
                    self.gmp.authenticate_with_token("expired-access")
                else:
                    self.gmp.authenticate("foo", "bad-password")
                self.assertFalse(self.gmp.is_authenticated())

    def test_authentication_state_before_transform(self):
        self.gmp = self.gmp_class(
            self.connection, transform=EtreeCheckCommandTransform()
        )
        self.gmp.authenticate_with_token("access")
        self.connection.read.return_value(
            b'<authenticate_response status="503" status_text="JWT session limit reached"/>'
        )
        with self.assertRaises(GvmServerError) as error:
            self.gmp.authenticate("foo", "bar", request_token=True)
        self.assertEqual(error.exception.status, "503")
        self.assertFalse(self.gmp.is_authenticated())

    def test_token_response_fields(self):
        for method in ("login", "refresh"):
            with self.subTest(method=method):
                self.gmp = self.gmp_class(
                    self.connection, transform=EtreeTransform()
                )
                root = (
                    "authenticate_response"
                    if method == "login"
                    else "refresh_token_response"
                )
                self.connection.read.return_value(
                    (
                        f'<{root} status="200"><token>new-access</token>'
                        "<refresh_token>new-refresh</refresh_token>"
                        "<refresh_token_expiration_time>1800000900</refresh_token_expiration_time>"
                        f"</{root}>"
                    ).encode()
                )
                response = (
                    self.gmp.authenticate("foo", "bar", request_token=True)
                    if method == "login"
                    else self.gmp.refresh_token("old-access", "old-refresh")
                )
                self.assertEqual(response.findtext("token"), "new-access")
                self.assertEqual(
                    response.findtext("refresh_token"), "new-refresh"
                )
                self.assertEqual(
                    response.findtext("refresh_token_expiration_time"),
                    "1800000900",
                )

    def test_refresh_token_renew(self):
        for renew, attribute in (
            (None, b""),
            (False, b' renew="0"'),
            (True, b' renew="1"'),
        ):
            with self.subTest(renew=renew):
                self.gmp.refresh_token("access", "refresh", renew=renew)
                self.connection.send.has_been_called_with(
                    b"<refresh_token" + attribute + b"><token>access</token>"
                    b"<refresh_token>refresh</refresh_token></refresh_token>"
                )
                self.assertFalse(self.gmp.is_authenticated())

    def test_refresh_preserves_authentication_state(self):
        for authenticated in (False, True):
            for status in (200, 400, 503):
                with self.subTest(authenticated=authenticated, status=status):
                    self.gmp = self.gmp_class(self.connection)
                    if authenticated:
                        self.connection.read.return_value(
                            b'<authenticate_response status="200"/>'
                        )
                        self.gmp.authenticate_with_token("access")
                    self.connection.read.return_value(
                        f'<refresh_token_response status="{status}"/>'.encode()
                    )
                    response = self.gmp.refresh_token(
                        "expired-access", "refresh"
                    )
                    self.connection.send.has_been_called_with(
                        b"<refresh_token><token>expired-access</token>"
                        b"<refresh_token>refresh</refresh_token></refresh_token>"
                    )
                    self.assertIn(f'status="{status}"', response)
                    self.assertEqual(self.gmp.is_authenticated(), authenticated)

    def test_refresh_error_transform_preserves_state(self):
        self.gmp = self.gmp_class(
            self.connection, transform=EtreeCheckCommandTransform()
        )
        self.gmp.authenticate_with_token("access")
        self.connection.read.return_value(
            b'<refresh_token_response status="400"/>'
        )
        with self.assertRaises(GvmResponseError):
            self.gmp.refresh_token("expired-access", "consumed-refresh")
        self.assertTrue(self.gmp.is_authenticated())

    def test_logout(self):
        self.gmp.authenticate("foo", "bar")
        self.gmp.logout()
        self.connection.send.has_been_called_with(b"<logout/>")
        self.assertFalse(self.gmp.is_authenticated())

    def test_token_logout_before_authentication(self):
        self.gmp.logout(access_token="expired-access", refresh_token="refresh")
        self.connection.send.has_been_called_with(
            b'<logout token="1"><token>expired-access</token>'
            b"<refresh_token>refresh</refresh_token></logout>"
        )
        self.assertFalse(self.gmp.is_authenticated())

    def test_token_logout_after_authentication(self):
        self.gmp.authenticate_with_token("access")
        self.gmp.logout(access_token="access", refresh_token="refresh")
        self.assertFalse(self.gmp.is_authenticated())

    def test_logout_failure_preserves_state(self):
        for status in (400, 503):
            with self.subTest(status=status):
                self.gmp = self.gmp_class(
                    self.connection, transform=EtreeCheckCommandTransform()
                )
                self.connection.read.return_value(
                    b'<authenticate_response status="200"/>'
                )
                self.gmp.authenticate_with_token("access")
                self.connection.read.return_value(
                    f'<logout_response status="{status}"/>'.encode()
                )
                error = GvmResponseError if status == 400 else GvmServerError
                with self.assertRaises(error):
                    self.gmp.logout(
                        access_token="access", refresh_token="refresh"
                    )
                self.assertTrue(self.gmp.is_authenticated())

    def test_logout_state_before_transform(self):
        self.gmp = self.gmp_class(self.connection, transform=EtreeTransform())
        self.gmp.authenticate_with_token("access")
        self.connection.read.return_value(b'<logout_response status="200"/>')
        response = self.gmp.logout()
        self.assertEqual(response.tag, "logout_response")
        self.assertFalse(self.gmp.is_authenticated())

    def test_missing_tokens_do_not_send_request(self):
        for method, args, kwargs in (
            ("authenticate_with_token", ("",), {}),
            ("refresh_token", ("", "refresh"), {}),
            ("refresh_token", ("access", ""), {}),
            ("logout", (), {"access_token": "access"}),
            ("logout", (), {"refresh_token": "refresh"}),
        ):
            with self.subTest(method=method, args=args, kwargs=kwargs):
                with self.assertRaises(RequiredArgument):
                    getattr(self.gmp, method)(*args, **kwargs)
        self.connection.send.has_not_been_called()

    def test_disconnect_clears_state_without_logout(self):
        self.gmp.authenticate_with_token("access")
        self.gmp.disconnect()
        self.assertFalse(self.gmp.is_authenticated())
        self.assertFalse(self.gmp.is_connected())
        self.connection.send.has_been_called_times(1)

    def test_context_exit_does_not_revoke_session(self):
        with self.gmp:
            self.gmp.authenticate("foo", "bar", request_token=True)
        self.assertFalse(self.gmp.is_authenticated())
        self.connection.send.has_been_called_times(1)

    def test_transport_failure_clears_state(self):
        self.gmp.authenticate_with_token("access")
        with patch.object(
            self.connection, "read", side_effect=OSError("connection lost")
        ):
            with self.assertRaises(OSError):
                self.gmp.refresh_token("access", "refresh")
        self.assertFalse(self.gmp.is_authenticated())
        self.assertFalse(self.gmp.is_connected())
