# SPDX-FileCopyrightText: 2026 Greenbone AG
#
# SPDX-License-Identifier: GPL-3.0-or-later

from gvm.errors import RequiredArgument
from gvm.protocols.core import Request
from gvm.utils import to_bool
from gvm.xml import XmlCommand

from ..v224 import Authentication as AuthenticationV224


class Authentication(AuthenticationV224):
    @classmethod
    def authenticate(
        cls, username: str, password: str, *, request_token: bool = False
    ) -> Request:
        """Authenticate with a username and password.

        Args:
            username: Username.
            password: Password.
            request_token: Whether to request an access and refresh token pair.

        Raises:
            RequiredArgument: If username or password is not provided.
        """
        if not username:
            raise RequiredArgument(
                function=cls.authenticate.__name__, argument="username"
            )
        if not password:
            raise RequiredArgument(
                function=cls.authenticate.__name__, argument="password"
            )

        cmd = XmlCommand("authenticate")
        if request_token:
            cmd.set_attribute("token", "1")
        credentials = cmd.add_element("credentials")
        credentials.add_element("username", username)
        credentials.add_element("password", password)
        return cmd

    @classmethod
    def authenticate_with_token(cls, access_token: str) -> Request:
        """Authenticate with an access JWT.

        Args:
            access_token: Unexpired access JWT.

        Raises:
            RequiredArgument: If access_token is not provided.
        """
        if not access_token:
            raise RequiredArgument(
                function=cls.authenticate_with_token.__name__,
                argument="access_token",
            )

        cmd = XmlCommand("authenticate")
        cmd.add_element("credentials").add_element("token", access_token)
        return cmd

    @classmethod
    def refresh_token(
        cls,
        access_token: str,
        refresh_token: str,
        *,
        renew: bool | None = None,
    ) -> Request:
        """Rotate an access and refresh token pair.

        Args:
            access_token: Access JWT, which may be expired.
            refresh_token: Current refresh token.
            renew: Whether to extend the session deadline. False preserves
                the existing expiration. True grants the configured lifetime.
                If omitted, gvmd uses renewal behavior.

        Raises:
            RequiredArgument: If either token is not provided.
        """
        if not access_token:
            raise RequiredArgument(
                function=cls.refresh_token.__name__, argument="access_token"
            )
        if not refresh_token:
            raise RequiredArgument(
                function=cls.refresh_token.__name__, argument="refresh_token"
            )

        cmd = XmlCommand("refresh_token")
        if renew is not None:
            cmd.set_attribute("renew", to_bool(renew))
        cmd.add_element("token", access_token)
        cmd.add_element("refresh_token", refresh_token)
        return cmd

    @classmethod
    def logout(
        cls,
        *,
        access_token: str | None = None,
        refresh_token: str | None = None,
    ) -> Request:
        """Log out the connection or revoke a token session.

        Args:
            access_token: Access JWT, which may be expired. Must be supplied
                together with refresh_token for token-based logout.
            refresh_token: Refresh token identifying the session to revoke.

        Raises:
            RequiredArgument: If either token is missing in token mode.
        """
        cmd = XmlCommand("logout")
        if access_token is not None or refresh_token is not None:
            if not access_token:
                raise RequiredArgument(
                    function=cls.logout.__name__, argument="access_token"
                )
            if not refresh_token:
                raise RequiredArgument(
                    function=cls.logout.__name__, argument="refresh_token"
                )
            cmd.set_attribute("token", "1")
            cmd.add_element("token", access_token)
            cmd.add_element("refresh_token", refresh_token)
        return cmd
