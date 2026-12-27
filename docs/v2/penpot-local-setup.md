# Local Penpot on Batchlane-Uae

- [ ] Use Docker Desktop Linux containers and Node 22. Stage a matching self-hosted Penpot release in C:\BL-ECOSYSTEM\penpot-local with its compose.yaml, local configuration, all referenced images and the cached @penpot/mcp stable package. Stop if absent. This checkout does not provision them.
- [ ] Check the default Docker context points to the local named pipe. Require an isolated internal network, local database, cache and storage, telemetry and external integrations disabled, public URI http://localhost:9001 and only the frontend published on 127.0.0.1:9001. Keep outbound internet blocked. Use a fresh project and synthetic data.
- [ ] Run in PowerShell. Stop on any error. Leave the last command running.

```powershell
Set-Location C:\BL-ECOSYSTEM\penpot-local
docker --context default compose -p bl-penpot -f compose.yaml up -d --pull never --no-build
docker --context default compose -p bl-penpot -f compose.yaml ps
npx --offline --yes @penpot/mcp@stable
```

- [ ] Open http://localhost:9001 with a local test account. Load http://localhost:4400/manifest.json in Plugins and connect the plugin. Use a separate loopback-only client profile targeting http://localhost:4401/mcp. Keep the file open. Verify a read-only page list against the test file before editing. See [bridge setup](../penpot-mcp-setup.md#local-penpot-mcp-server).
- [ ] Stop the bridge with Ctrl+C and run `docker --context default compose -p bl-penpot -f compose.yaml stop` to retain data.
