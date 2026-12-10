#  SPDX-FileCopyrightText: 2025 Greenbone AG
#
#  SPDX-License-Identifier: GPL-3.0-or-later

from gvm.protocols.gmp.requests.next._active_directory import (
    ActiveDirectory,
    ActiveDirectoryObjectType,
    ActiveDirectorySearchScope,
)
from gvm.protocols.gmp.requests.next._agent_groups import AgentGroups
from gvm.protocols.gmp.requests.next._agent_installer_instructions import (
    AgentInstallerInstructionLanguageType,
    AgentInstallerInstructions,
)
from gvm.protocols.gmp.requests.next._agents import Agents
from gvm.protocols.gmp.requests.next._audit_report import AuditReport
from gvm.protocols.gmp.requests.next._auth import Authentication
from gvm.protocols.gmp.requests.next._credential_stores import CredentialStores
from gvm.protocols.gmp.requests.next._credentials import (
    ActiveDirectoryTlsMode,
    Credentials,
    CredentialStoreCredentialType,
    CredentialType,
)
from gvm.protocols.gmp.requests.next._features import (
    Features,
)
from gvm.protocols.gmp.requests.next._integration_configs import (
    IntegrationConfigs,
)
from gvm.protocols.gmp.requests.next._oci_image_targets import OCIImageTargets
from gvm.protocols.gmp.requests.next._report_applications import (
    ReportApplications,
)
from gvm.protocols.gmp.requests.next._report_closed_cves import (
    ReportClosedCVEs,
)
from gvm.protocols.gmp.requests.next._report_cves import (
    ReportCVEs,
)
from gvm.protocols.gmp.requests.next._report_errors import (
    ReportErrors,
)
from gvm.protocols.gmp.requests.next._report_exports import (
    ReportExports,
)
from gvm.protocols.gmp.requests.next._report_hosts import (
    ReportHosts,
)
from gvm.protocols.gmp.requests.next._report_operating_systems import (
    ReportOperatingSystems,
)
from gvm.protocols.gmp.requests.next._report_ports import (
    ReportPorts,
)
from gvm.protocols.gmp.requests.next._report_tls_certificates import (
    ReportTlsCertificates,
)
from gvm.protocols.gmp.requests.next._report_vulnerabilities import (
    ReportVulnerabilities,
)
from gvm.protocols.gmp.requests.next._scan_report import ScanReports
from gvm.protocols.gmp.requests.next._targets import (
    AliveTest,
    Targets,
    TargetSource,
)
from gvm.protocols.gmp.requests.next._tasks import Tasks
from gvm.protocols.gmp.requests.next._timezones import (
    Timezones,
)
from gvm.protocols.gmp.requests.next._web_application_targets import (
    WebApplicationTargets,
)

from .._entity_id import EntityID
from .._version import Version
from ..v227 import (
    Aggregates,
    AggregateStatistic,
    AlertCondition,
    AlertEvent,
    AlertMethod,
    Alerts,
    AuditReports,
    Audits,
    CertBundAdvisories,
    Cpes,
    CredentialFormat,
    Cves,
    DfnCertAdvisories,
    EntityType,
    Feed,
    FeedType,
    Filters,
    FilterType,
    Groups,
    Help,
    HelpFormat,
    Hosts,
    HostsOrdering,
    InfoType,
    Notes,
    Nvts,
    OperatingSystems,
    Overrides,
    Permissions,
    PermissionSubjectType,
    Policies,
    PortLists,
    PortRangeType,
    ReportConfigParameter,
    ReportConfigs,
    ReportFormats,
    ReportFormatType,
    Reports,
    ResourceNames,
    ResourceType,
    Results,
    Roles,
    ScanConfigs,
    Scanners,
    ScannerType,
    Schedules,
    SecInfo,
    Severity,
    SnmpAuthAlgorithm,
    SnmpPrivacyAlgorithm,
    SortOrder,
    SystemReports,
    Tags,
    Tickets,
    TicketStatus,
    TLSCertificates,
    TrashCan,
    UserAuthType,
    Users,
    UserSettings,
    Vulnerabilities,
)

__all__ = (
    "ActiveDirectory",
    "ActiveDirectoryObjectType",
    "ActiveDirectorySearchScope",
    "ActiveDirectoryTlsMode",
    "AgentGroups",
    "AgentInstallerInstructionLanguageType",
    "AgentInstallerInstructions",
    "Agents",
    "AggregateStatistic",
    "Aggregates",
    "AlertCondition",
    "AlertEvent",
    "AlertMethod",
    "Alerts",
    "AliveTest",
    "AuditReport",
    "AuditReports",
    "Audits",
    "Authentication",
    "CertBundAdvisories",
    "Cpes",
    "CredentialFormat",
    "CredentialStoreCredentialType",
    "CredentialStores",
    "CredentialType",
    "Credentials",
    "Cves",
    "DfnCertAdvisories",
    "EntityID",
    "EntityType",
    "Features",
    "Feed",
    "FeedType",
    "FilterType",
    "Filters",
    "Groups",
    "Help",
    "HelpFormat",
    "Hosts",
    "HostsOrdering",
    "InfoType",
    "IntegrationConfigs",
    "Notes",
    "Nvts",
    "OCIImageTargets",
    "OperatingSystems",
    "Overrides",
    "PermissionSubjectType",
    "Permissions",
    "Policies",
    "PortLists",
    "PortRangeType",
    "ReportApplications",
    "ReportCVEs",
    "ReportClosedCVEs",
    "ReportConfigParameter",
    "ReportConfigs",
    "ReportErrors",
    "ReportExports",
    "ReportFormatType",
    "ReportFormats",
    "ReportHosts",
    "ReportOperatingSystems",
    "ReportPorts",
    "ReportTlsCertificates",
    "ReportVulnerabilities",
    "Reports",
    "ResourceNames",
    "ResourceType",
    "Results",
    "Roles",
    "ScanConfigs",
    "ScanReports",
    "ScannerType",
    "Scanners",
    "Schedules",
    "SecInfo",
    "Severity",
    "SnmpAuthAlgorithm",
    "SnmpPrivacyAlgorithm",
    "SortOrder",
    "SystemReports",
    "TLSCertificates",
    "Tags",
    "TargetSource",
    "Targets",
    "Tasks",
    "TicketStatus",
    "Tickets",
    "Timezones",
    "TrashCan",
    "UserAuthType",
    "UserSettings",
    "Users",
    "Version",
    "Vulnerabilities",
    "WebApplicationTargets",
)
