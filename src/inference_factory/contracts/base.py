"""Base contract model with versioning."""

from pydantic import BaseModel, ConfigDict, Field

CONTRACTS_SCHEMA_VERSION = "1.0.0"


class VersionedModel(BaseModel):
    """Every contract carries an explicit schema version.

    Unknown fields are forbidden: a contract that arrives with fields this
    version does not understand fails closed instead of being silently
    truncated.
    """

    model_config = ConfigDict(extra="forbid", frozen=True)

    contract_version: str = Field(default=CONTRACTS_SCHEMA_VERSION)
