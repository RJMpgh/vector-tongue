"""Vector Tongue: A falsifiable, output-only framework for learning and testing
behavioral translation between AI models.
"""

__version__ = "0.3.0"
__author__ = "RJ Marler"

from .geometry import (
    cosine_similarity,
    cosine_distance,
    euclidean_distance,
    norm_shift,
    marler_drift_v1,
)
from .data import PairedExample, PairedDataset, split_dataset
from .models import (
    IdentityBaseline,
    TargetMeanBaseline,
    MeanShiftBaseline,
    AffineRidgeTranslator,
    OrthogonalTranslator,
)
from .evaluation import evaluate_experiment
from .provenance import verify_manifest
from .anchors import Anchor, AnchorRegistry, AnchorRegistryError, AnchorSpaceCalibrator, load_anchor_registry
from .mel import MELAtom, MELMessage, MELComparison, MELError, compare_mel, validate_mel_json
from .mel_policy import MELPolicy, MELPolicyReport, evaluate_mel_policy
from .registry import (
    RegistryEntry,
    TransparencyRegistry,
    TransparencyRegistryError,
    load_registry,
    verify_registry,
)

__all__ = [
    "cosine_similarity",
    "cosine_distance",
    "euclidean_distance",
    "norm_shift",
    "marler_drift_v1",
    "PairedExample",
    "PairedDataset",
    "split_dataset",
    "IdentityBaseline",
    "TargetMeanBaseline",
    "MeanShiftBaseline",
    "AffineRidgeTranslator",
    "OrthogonalTranslator",
    "evaluate_experiment",
    "verify_manifest",
    "Anchor",
    "AnchorRegistry",
    "AnchorRegistryError",
    "AnchorSpaceCalibrator",
    "load_anchor_registry",
    "MELAtom",
    "MELMessage",
    "MELComparison",
    "MELError",
    "compare_mel",
    "validate_mel_json",
    "MELPolicy",
    "MELPolicyReport",
    "evaluate_mel_policy",
    "RegistryEntry",
    "TransparencyRegistry",
    "TransparencyRegistryError",
    "load_registry",
    "verify_registry",
]
