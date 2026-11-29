"""Context assembly: prefix identity and hash-bound context packs (INF-071)."""

from inference_factory.context.context_pack_builder import (
    BLOCK_TYPES,
    BlockProvenance,
    ContextPack,
    ContextPackBlock,
    ContextPackBuilder,
    PackRequest,
)
from inference_factory.context.prefix_identity import (
    PrefixIdentityRecord,
    build_identity_record,
    compute_prefix_identity,
    reuse_allowed,
)

__all__ = [
    "BLOCK_TYPES",
    "BlockProvenance",
    "ContextPack",
    "ContextPackBlock",
    "ContextPackBuilder",
    "PackRequest",
    "PrefixIdentityRecord",
    "build_identity_record",
    "compute_prefix_identity",
    "reuse_allowed",
]
