<p align="center">
  <img src="assets/omega-iota.svg" alt="OmegaIota logo" width="120" />
</p>

<!-- omega-product-overview -->
# Ω.Ι — OmegaIota

Identity and authentication based on SIWE and SIWx. Current baseline: source registry; product implementation remains pending.

---
<!-- end omega-product-overview -->

# Ω.Ι — OmegaIota

Identity & Authentication | OmegaShell

Independent product repository. Source-collection baseline; not a released authentication service.

## Design basis

- SIWE (EIP-4361) for Ethereum authentication.
- SIWx (CAIP-122) for chain-agnostic authentication.
- Chain-specific verification adapters; Bitcoin and TRON support must be evaluated and tested.
- Authentication is separate from authorization, including token-gated access.

## Collected sources

| Candidate | Direct upstream | Organization fork |
|---|---|---|
| SIWE | [spruceid/siwe](https://github.com/spruceid/siwe) | [OmegaIota-SIWE](https://github.com/OmegaShell/OmegaIota-SIWE) |
| SIWx | [LearnWeb3DAO/siwx](https://github.com/LearnWeb3DAO/siwx) | [OmegaIota-SIWx](https://github.com/OmegaShell/OmegaIota-SIWx) |
| OIDC | [spruceid/siwe-oidc](https://github.com/spruceid/siwe-oidc) | [OmegaIota-OIDC](https://github.com/OmegaShell/OmegaIota-OIDC) |
| SIWE-Python | [spruceid/siwe-py](https://github.com/spruceid/siwe-py) | [OmegaIota-SIWE-Python](https://github.com/OmegaShell/OmegaIota-SIWE-Python) |
| SIWE-Go | [spruceid/siwe-go](https://github.com/spruceid/siwe-go) | [OmegaIota-SIWE-Go](https://github.com/OmegaShell/OmegaIota-SIWE-Go) |

See [sources.json](sources.json) for verified fork provenance and pinned commits. No runtime or implementation language has been selected. No product-specific executable implementation is claimed.
