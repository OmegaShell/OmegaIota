<p align="center">
  <img src="assets/omega-iota.svg" alt="OmegaIota logo" width="120" />
</p>

<!-- omega-product-overview -->
<h1 align="center">Ω.Ι — OmegaIota</h1>
<p align="center"><strong>Identity Profile</strong></p>

OmegaIota is the shared customer identity and profile service, connecting user accounts, verified wallet associations and authorization to Omega products.

<!-- omega-maturity-v2 -->

## Development at a glance

<img src="https://raw.githubusercontent.com/OmegaShell/.github/main/profile/assets/maturity-2.svg" width="156" alt="Development — 2/6"/> **Development · 2/6** — Identity engine integration

Keycloak and OpenFGA selected; real identity service and profile application not yet integrated.

**Source strategy:** [Pinned source collection](https://github.com/OmegaShell/OmegaIota/tree/source-collection/sources). SIWE family is a later identity capability; Craft references are shared, not duplicate forks. [OmegaIota-Keycloak](https://github.com/OmegaShell/OmegaIota-Keycloak) · [OmegaIota-OpenFGA](https://github.com/OmegaShell/OmegaIota-OpenFGA) · [OmegaIota-SIWE](https://github.com/OmegaShell/OmegaIota-SIWE) · [OmegaIota-SIWx](https://github.com/OmegaShell/OmegaIota-SIWx) · [OmegaIota-OIDC](https://github.com/OmegaShell/OmegaIota-OIDC) · [OmegaIota-SIWE-Python](https://github.com/OmegaShell/OmegaIota-SIWE-Python) · [OmegaIota-SIWE-Go](https://github.com/OmegaShell/OmegaIota-SIWE-Go) · [OmegaDelta-CollabCraft](https://github.com/OmegaShell/OmegaDelta-CollabCraft) · [Omega-Gateway](https://github.com/OmegaShell/Omega-Gateway)

**Next step:** Implement Google and administrator-provisioned sign-in, persistent profiles and verified wallet association; test authorization.

**Commercial launch:** separate product-owner acceptance; not certified by this review.

[Six-stage maturity model](https://github.com/OmegaShell#six-stage-product-maturity) · Updated 2026-12-21

<!-- end omega-maturity-v2 -->

## Capabilities & Development Goals

- Wallet-based authentication
- Sign-In with Ethereum and multi-chain identity
- Cryptographic signature verification
- Application authentication
- Identity interoperability
- Integration with access control and authorization services.

## Ecosystem Integration

OmegaIota is designed to provide shared identity services across the Omega ecosystem.

## Current Status

Keycloak and OpenFGA selected; real service integration is pending.

## Origin & License

Keycloak and OpenFGA are selected for initial identity and authorization; SIWE and SIWx are preserved for later capabilities.

[OmegaShell ecosystem](https://github.com/OmegaShell)


<!-- end omega-product-overview -->

## Implementation notes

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

## Phase 03 prototype

See [resource server setup](docs/phase03.md) for the Python adapter added after the source collection baseline.
