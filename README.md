# zeus-control-plugins
## Zeus Control plugin preview

Requires the dashboard plugin preview with extension API 1. Beta 6.2 does not load this catalog. In System → Plugins, check GitHub or import catalog.json, then install and enable Liquidity monitor. Open Auto Rebalance to see channels below, within and above the configured local balance band. Local balance percentage uses total owned liquidity divided by total capacity. The default band is 25–75%, inclusive. Offline channels with known balances count.

Packages are JSON data. No executable code, credentials, wallet access or payments are involved. The dashboard renders the specified metrics and validates the catalog against its pinned Ed25519 public key. An installation or upgrade starts disabled.

## Publishing

Edit the package JSON and increase its three-part version. Use a unique lowercase identifier. Supported slots are automation, autoFees, treasury, records, statistics and map. Metrics are below, inside, above, local_percent, online, channels and peers. Choose one or both of cln and lnd. The lower threshold is 1–49 percent and the upper threshold is its complement.

The maintainer signs the complete catalog offline with Python 3 and OpenSSL 3. Supply the private key path outside the repository, a strictly increasing catalog sequence, and every package file to include.

    python3 sign.py /secure/path/preview.pem 2 liquidity.json

Review and commit only the package sources and resulting catalog.json. Never commit signing material. Keep the catalog below 24 KB. A key change requires a dashboard trust update. The preview signing key is separate from the Zeus release key.
