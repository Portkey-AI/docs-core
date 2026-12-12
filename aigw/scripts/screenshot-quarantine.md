# Quarantined Screenshots (DOCS-92)

Generated from `aigw/scripts/screenshot_quarantine.json`. All images listed below fail the clean-tenant screenshot policy (`aigw/scripts/screenshot-policy.md`) and must be re-captured from a clean synthetic tenant or removed. Do not add new entries to the quarantine.

## Summary

- **Total quarantined images:** 113
- **Customer names / slugs (P0):** 16
- **Credentials, IPs, emails, cloud/tenant IDs (P0):** 14
- **Employee names / handles only (P1):** 83
- **Currently referenced by `aigw/` pages:** 11

## Referenced by `aigw/` pages (re-capture first)

| Image | Categories | Reason | `aigw/` pages |
|---|---|---|---|
| `images/libraries/dspy-traces.gif` | credentials_and_identifiers | Live client IP header | `aigw/integrations/libraries/dspy.mdx` |
| `images/agent-gateway/skills-and-capabilities.png` | employees | Employee name/handle: Naren / Naresh C | `aigw/product/agent-gateway/registry.mdx` |
| `images/aigw/scm-log-viewer-audit-logs.png` | employees | Employee name/handle: Vrushank Vyas | `aigw/product/enterprise-offering/audit-logs.mdx` |
| `images/autogen/autogen-3.gif` | employees | Employee name/handle: Vrushank Vyas | `aigw/integrations/agents/control-flow.mdx` |
| `images/autogen/autogen-4.gif` | employees | Employee name/handle: Vrushank Vyas | `aigw/integrations/agents/bring-your-own-agents.mdx`, `aigw/integrations/agents/langchain-agents.mdx`, `aigw/integrations/agents/openai-swarm.mdx`, `aigw/integrations/agents/phidata.mdx` |
| `images/autogen/autogen-5.gif` | employees | Employee name/handle: Vrushank Vyas | `aigw/integrations/agents/llama-agents.mdx` |
| `images/cas-github-consent.png` | employees | Employee name/handle: Devansh Dubey | `aigw/product/mcp-gateway/authentication/cas.mdx` |
| `images/directory-sync/security-keys-user-created.jpg` | employees | Employee name/handle: Sumedh Kotha | `aigw/product/enterprise-offering/org-management/directory-sync/cie-directory-sync.mdx` |
| `images/directory-sync/security-keys-user-tab.jpg` | employees | Employee/internal tenant: Visarg | `aigw/product/enterprise-offering/org-management/directory-sync/cie-directory-sync.mdx` |
| `images/integrations/analytics-new-gif.gif` | employees | Employee name/handle: Naren / Naresh C; Employee name/handle: Vrushank Vyas | `aigw/integrations/agents.mdx` |
| `images/llms/azure/azure-1.2.png` | employees | Employee name/handle: Siddharth Sambharia | `aigw/integrations/llms/azure-foundry.mdx`, `aigw/integrations/llms/azure-openai/azure-openai.mdx` |

## Customer names and slugs (16)

| Image | Source | Reason | Referenced by |
|---|---|---|---|
| `images/custom-model.gif` | ocr+manual | Customer names: Holcim, Tibra, Perficient, Trajector, Protego (visual audit; low-res GIF) | `integrations/llms/azure-foundry.mdx`, `product/model-catalog/custom-models.mdx` |
| `images/guardrails/org-switcher.png` | ocr | Customer name: Protego | `product/enterprise-offering/access-control-management.mdx`, `virtual_key_old/product/enterprise-offering/access-control-management.mdx` |
| `images/mcp-gateway/workspace-mcp-connection-url.png` | ocr | Customer MCP server: linear-bain; Customer MCP server: linear-skydio; Employee name/handle: Ayush Garg; Employee name/handle: Devansh Dubey; Employee name/handle: Nikhil Kanda; Employee name/handle: Siddharth Sambharia; Employee name/handle: Swapnil Roy; Employee name/handle: Vrushank Vyas | `product/mcp-gateway/quickstart.mdx` |
| `images/mcp-gateway/workspave-user-access.png` | ocr | Customer MCP server: linear-bain; Employee name/handle: Arvinder Singh; Employee name/handle: Ayush Garg; Employee name/handle: Chandeep; Employee name/handle: Chandra Kiran; Employee name/handle: Devansh Dubey; Employee name/handle: Drishti Shah | `snippets/mcp-gateway/access-control.mdx` |
| `images/product/administration/workspace-budget-and-rate-limits.png` | ocr | Customer name: Protego | `product/administration/enforce-workspace-budget-limts-and-rate-limits.mdx` |
| `images/product/model-catalog/integrations-page.png` | manual | Customer name: Protego in org switcher (visual audit; small sidebar text) | `integrations/agents/agno-ai.mdx`, `integrations/agents/mastra-agents.mdx`, `integrations/llms/azure-foundry.mdx`, `integrations/llms/azure-openai/azure-openai.mdx` (+2 more) |
| `images/product/model-catalog/model-catalog-add-provider-credentials-v2.png` | ocr | Customer name: Protego | `product/model-catalog.mdx` |
| `images/product/model-catalog/model-catalog-add-provider-details-v2.png` | ocr | Customer name: Protego | `product/model-catalog.mdx` |
| `images/product/model-catalog/model-catalog-integrations-overview-v3.png` | ocr | Customer name: Protego | `product/model-catalog.mdx` |
| `images/product/model-catalog/model-catalog-model-provisioning-settings-v2.png` | ocr | Customer name: Protego | `product/model-catalog.mdx` |
| `images/product/model-catalog/model-catalog-workspace-provisioning-interface-v2.png` | ocr | Customer name: Protego; Employee name/handle: Akhil Menon | `product/model-catalog.mdx` |
| `images/product/product-10-1.avif` | ocr | Customer name: Protego; Employee name/handle: Akhil Menon | `product/observability/logs.mdx`, `virtual_key_old/product/observability/logs.mdx` |
| `images/product/product-8-1.avif` | ocr | Customer name: Protego; Employee name/handle: Akhil Menon | `product/observability/logs.mdx`, `virtual_key_old/product/observability/logs.mdx` |
| `images/product/prompts/prompt-library.png` | ocr | Customer name: Protego | `guides/coding-agents/agent-cli.mdx`, `guides/coding-agents/skills.mdx`, `product/prompt-engineering-studio/prompt-library.mdx`, `virtual_key_old/product/prompt-engineering-studio/prompt-library.mdx` |
| `images/providersandmodels.gif` | ocr | Customer name: Holcim; Customer name: Tibra; Employee name/handle: Ayush Garg; Employee name/handle: Drishti Shah; Employee name/handle: Rohit Agarwal; Employee name/handle: Siddharth Sambharia; Employee name/handle: Vrushank Vyas | _unreferenced_ |
| `providersandmodels.gif` | ocr | Customer name: Protego; Employee name/handle: Avanish Yadav; Employee name/handle: Drishti Shah; Employee name/handle: Naren / Naresh C | `product/model-catalog.mdx` |

## Credentials, IPs, emails, and cloud/tenant IDs (14)

| Image | Source | Reason | Referenced by |
|---|---|---|---|
| `images/audit-logs.gif` | ocr | Employee name/handle: Siddharth Sambharia; Employee name/handle: Vrushank Vyas; Live client IP header | `api-reference/admin-api/introduction.mdx` |
| `images/customer-support/portal-create-ticket-form.png` | ocr | Employee name/handle: Siddharth Sambharia; Real Portkey employee email | `enterprise/customer-support/portal.mdx` |
| `images/customer-support/portal-members-page.png` | ocr | Employee name/handle: Siddharth Sambharia; Real Portkey employee email | `enterprise/customer-support/portal.mdx` |
| `images/enterprise/cloud-marketplace/aws/aws-marketplace-5.png` | ocr | Employee name/handle: Vatsal; Real AWS account ID | `product/enterprise-offering/cloud-marketplace/aws.mdx`, `self-hosting/hybrid-deployments/aws/marketplace.mdx`, `virtual_key_old/product/enterprise-offering/cloud-marketplace/aws.mdx` |
| `images/integrations/continue-dev-config.png` | ocr | Employee name/handle: Swapnil Roy; Local developer home path | `integrations/libraries/continue-dev.mdx` |
| `images/integrations/owui-metadata.png` | ocr | Employee name/handle: Siddharth Sambharia; Real Portkey employee email | `integrations/libraries/openwebui.mdx` |
| `images/libraries/cursor.png` | ocr | Employee name/handle: Thushara Shenoi; Real Portkey employee email | `integrations/libraries/cursor.mdx` |
| `images/libraries/dspy-traces.gif` | ocr | Live client IP header | `aigw/integrations/libraries/dspy.mdx`, `integrations/libraries/dspy.mdx`, `virtual_key_old/integrations/libraries/dspy.mdx` |
| `images/llms/azure/azure-openai-5.png` | ocr | Employee name/handle: Siddharth Sambharia; Real Azure subscription ID | `integrations/llms/azure-openai/azure-openai.mdx` |
| `images/llms/azure/azure-openai-6.png` | ocr | Employee name/handle: Siddharth Sambharia; Real Azure subscription ID | `integrations/llms/azure-openai/azure-openai.mdx` |
| `images/mcp-gateway/server-overview.png` | ocr | Personal ngrok tunnel URL; ngrok tunnel with IPv6 prefix | `product/mcp-gateway/mcp-registry.mdx` |
| `images/product/ai-gateway/realtime-logs.png` | ocr | Employee name/handle: Naren / Naresh C; Leaked client IP address; Live WebSocket handshake key header; Live client IP header | `product/ai-gateway/realtime-api.mdx`, `virtual_key_old/product/ai-gateway/realtime-api.mdx` |
| `images/product/users-analytics.avif` | ocr | Employee name/handle: Akhil Menon; Employee name/handle: Chandra Kiran; Employee name/handle: Muddhit Baid; Employee name/handle: Prabhash Varma; Employee name/handle: Siva Durga; Employee name/handle: Thushara Shenoi; OAuth identity token | `product/observability/analytics.mdx`, `virtual_key_old/product/observability/analytics.mdx` |
| `images/scim/azure/create.png` | ocr | Employee name/handle: Mahesh; Real signed-in Entra identity | `product/enterprise-offering/org-management/scim/azure-ad.mdx`, `virtual_key_old/product/enterprise-offering/org-management/scim/azure-ad.mdx` |

## Employee names and handles (83)

| Image | Source | Reason | Referenced by |
|---|---|---|---|
| `guides/prompts/ultimate-ai-sdr/new-prompt.gif` | ocr | Employee name/handle: Naren / Naresh C; Employee name/handle: Vrushank Vyas | _unreferenced_ |
| `images/admin-api/making-key.gif` | ocr | Employee name/handle: Nikhil Kanda; Employee name/handle: Rohit Agarwal; Employee name/handle: Siddharth Sambharia; Employee name/handle: Vrushank Vyas | `api-reference/admin-api/introduction.mdx` |
| `images/agent-gateway/agent-server.png` | ocr | Employee name/handle: Naren / Naresh C | `product/agent-gateway/quickstart.mdx` |
| `images/agent-gateway/api-key-scopes-for-agent-invoke.png` | ocr | Employee name/handle: Naren / Naresh C; Employee name/handle: Siddharth Sambharia | `product/agent-gateway/quickstart.mdx` |
| `images/agent-gateway/log.png` | ocr | Employee name/handle: Naren / Naresh C | `product/agent-gateway/servers.mdx` |
| `images/agent-gateway/provision-workspaces.png` | ocr | Employee name/handle: Harshit Kumar; Employee name/handle: Mahesh | `product/agent-gateway/quickstart.mdx`, `product/agent-gateway/registry.mdx` |
| `images/agent-gateway/skills-and-capabilities.png` | ocr | Employee name/handle: Naren / Naresh C | `aigw/product/agent-gateway/registry.mdx`, `product/agent-gateway/registry.mdx` |
| `images/aigw/scm-log-viewer-audit-logs.png` | ocr | Employee name/handle: Vrushank Vyas | `aigw/product/enterprise-offering/audit-logs.mdx` |
| `images/autogen/audit-logs.png` | ocr | Employee name/handle: Sabbyasachi Roy; Employee name/handle: Siddharth Sambharia; Employee name/handle: Vrushank Vyas | _unreferenced_ |
| `images/autogen/autogen-1.gif` | ocr | Employee name/handle: Vrushank Vyas | _unreferenced_ |
| `images/autogen/autogen-2.gif` | ocr | Employee name/handle: Vrushank Vyas | `virtual_key_old/integrations/agents/autogen.mdx` |
| `images/autogen/autogen-3.gif` | ocr | Employee name/handle: Vrushank Vyas | `aigw/integrations/agents/control-flow.mdx`, `integrations/agents/control-flow.mdx`, `virtual_key_old/integrations/agents/control-flow.mdx` |
| `images/autogen/autogen-4.gif` | ocr | Employee name/handle: Vrushank Vyas | `aigw/integrations/agents/bring-your-own-agents.mdx`, `aigw/integrations/agents/langchain-agents.mdx`, `aigw/integrations/agents/openai-swarm.mdx`, `aigw/integrations/agents/phidata.mdx` (+8 more) |
| `images/autogen/autogen-5.gif` | ocr | Employee name/handle: Vrushank Vyas | `aigw/integrations/agents/llama-agents.mdx`, `integrations/agents/llama-agents.mdx`, `virtual_key_old/integrations/agents/llama-agents.mdx` |
| `images/autogen/feedback.png` | ocr | Employee name/handle: Siddharth Sambharia | _unreferenced_ |
| `images/cas-github-consent.png` | ocr | Employee name/handle: Devansh Dubey | `aigw/product/mcp-gateway/authentication/cas.mdx` |
| `images/changelog/MCP Gateway for Higher Education (1).png` | ocr | Employee name/handle: Vrushank Vyas | _unreferenced_ |
| `images/changelog/Webinar Dark (2).png` | ocr | Employee name/handle: Vrushank Vyas | _unreferenced_ |
| `images/changelog/Webinar Dark (4).png` | ocr | Employee name/handle: Rohit Agarwal | _unreferenced_ |
| `images/changelog/Webinar Dark (7).png` | ocr | Employee name/handle: Vrushank Vyas | _unreferenced_ |
| `images/changelog/felipe-testimonial.jpeg` | ocr | Employee name/handle: Vrushank Vyas | `changelog/2024/nov.mdx` |
| `images/changelog/image(33).png` | ocr | Employee name/handle: Rohit Agarwal | _unreferenced_ |
| `images/changelog/june-test.png` | ocr | Employee name/handle: Vrushank Vyas | `changelog/2025/june.mdx` |
| `images/changelog/portkey-net+webinar.png` | ocr | Employee name/handle: Vrushank Vyas | _unreferenced_ |
| `images/changelog/prompt-labels.gif` | ocr | Employee name/handle: Thushara Shenoi | `changelog/2024/nov.mdx`, `product/prompt-engineering-studio/prompt-versioning.mdx`, `virtual_key_old/product/prompt-engineering-studio/prompt-versioning.mdx` |
| `images/cost.png` | ocr | Employee name/handle: Siddharth Sambharia | `guides/coding-agents/agent-cli.mdx`, `product/coding-agent.mdx` |
| `images/customer-support/issue-details-portal.png` | ocr | Employee name/handle: Ayush Garg; Employee name/handle: Siddharth Sambharia; Employee name/handle: Vrushank Vyas; Employee/internal tenant: Visarg | `enterprise/customer-support/portal.mdx` |
| `images/customer-support/portal-issues-page-deafult-view.png` | ocr | Employee name/handle: Siddharth Sambharia | `enterprise/customer-support/portal.mdx` |
| `images/directory-sync/security-keys-user-created.jpg` | ocr | Employee name/handle: Sumedh Kotha | `aigw/product/enterprise-offering/org-management/directory-sync/cie-directory-sync.mdx`, `product/enterprise-offering/org-management/directory-sync/cie-directory-sync.mdx` |
| `images/directory-sync/security-keys-user-tab.jpg` | ocr | Employee/internal tenant: Visarg | `aigw/product/enterprise-offering/org-management/directory-sync/cie-directory-sync.mdx`, `product/enterprise-offering/org-management/directory-sync/cie-directory-sync.mdx` |
| `images/enterprise/cloud-marketplace/aws/aws-marketplace-1.png` | ocr | Employee name/handle: Vatsal | `product/enterprise-offering/cloud-marketplace/aws.mdx`, `self-hosting/hybrid-deployments/aws/marketplace.mdx`, `virtual_key_old/product/enterprise-offering/cloud-marketplace/aws.mdx` |
| `images/enterprise/cloud-marketplace/aws/aws-marketplace-2.png` | ocr | Employee name/handle: Vatsal | `product/enterprise-offering/cloud-marketplace/aws.mdx`, `self-hosting/hybrid-deployments/aws/marketplace.mdx`, `virtual_key_old/product/enterprise-offering/cloud-marketplace/aws.mdx` |
| `images/enterprise/cloud-marketplace/aws/aws-marketplace-3.png` | ocr | Employee name/handle: Vatsal | `product/enterprise-offering/cloud-marketplace/aws.mdx`, `self-hosting/hybrid-deployments/aws/marketplace.mdx`, `virtual_key_old/product/enterprise-offering/cloud-marketplace/aws.mdx` |
| `images/enterprise/cloud-marketplace/aws/aws-marketplace-4.png` | ocr | Employee name/handle: Vatsal | `product/enterprise-offering/cloud-marketplace/aws.mdx`, `self-hosting/hybrid-deployments/aws/marketplace.mdx`, `virtual_key_old/product/enterprise-offering/cloud-marketplace/aws.mdx` |
| `images/guardrails/start-hooks/01-guardrails-create.png` | ocr | Employee name/handle: Naren / Naresh C; Employee name/handle: Sumedh Kotha | `product/guardrails/start-hooks.mdx` |
| `images/guardrails/team-members.png` | ocr | Employee name/handle: Akhil Menon; Employee name/handle: Arvinder Singh; Employee name/handle: Naren / Naresh C; Employee name/handle: Nikhil Kanda; Employee name/handle: Siva Durga; Employee name/handle: Sumedh Kotha | `product/enterprise-offering/access-control-management.mdx`, `virtual_key_old/product/enterprise-offering/access-control-management.mdx` |
| `images/guides/image-3.avif` | ocr | Employee name/handle: Vrushank Vyas | `guides/prompts/build-a-chatbot-using-portkeys-prompt-templates.mdx` |
| `images/guides/prompts/company-infomration.png` | ocr | Employee name/handle: Siddharth Sambharia | `guides/prompts/llm-as-a-judge.mdx` |
| `images/guides/prompts/examples-llm-as-a-judge.png` | ocr | Employee name/handle: Siddharth Sambharia | `guides/prompts/llm-as-a-judge.mdx` |
| `images/guides/prompts/guidelines.png` | ocr | Employee name/handle: Siddharth Sambharia | `guides/prompts/llm-as-a-judge.mdx` |
| `images/guides/prompts/logs-prompt.png` | ocr | Employee name/handle: Siddharth Sambharia | `guides/prompts/llm-as-a-judge.mdx` |
| `images/guides/prompts/main-judge.png` | ocr | Employee name/handle: Siddharth Sambharia | `guides/prompts/llm-as-a-judge.mdx` |
| `images/guides/use-case-3.png` | ocr | Employee name/handle: Vrushank Vyas | `guides/use-cases/emotions-with-gpt-4o.mdx` |
| `images/integrations/analytics-new-gif.gif` | ocr | Employee name/handle: Naren / Naresh C; Employee name/handle: Vrushank Vyas | `aigw/integrations/agents.mdx`, `integrations/agents.mdx`, `virtual_key_old/integrations/agents.mdx` |
| `images/integrations/config-dashboard.png` | ocr | Employee name/handle: Siddharth Sambharia | _unreferenced_ |
| `images/integrations/image-gen-logs.png` | ocr | Employee name/handle: Siddharth Sambharia | `integrations/libraries/openwebui.mdx` |
| `images/integrations/openwebui-edit-connection.png` | ocr | Employee name/handle: Siddharth Sambharia | `integrations/libraries/openwebui.mdx` |
| `images/integrations/openwebui-settings-connection-page.png` | ocr | Employee name/handle: Siddharth Sambharia | `integrations/libraries/openwebui.mdx` |
| `images/integrations/openwebui.png` | ocr | Employee name/handle: Siddharth Sambharia | `virtual_key_old/integrations/libraries/openwebui.mdx` |
| `images/libraries/claude-desktop-log-detail.png` | ocr | Employee name/handle: Naren / Naresh C | `integrations/libraries/claude-desktop-developers.mdx` |
| `images/libraries/claude-desktop-logs-success.png` | ocr | Employee name/handle: Naren / Naresh C | `integrations/libraries/claude-desktop-developers.mdx` |
| `images/libraries/create_virtual_key.gif` | ocr | Employee name/handle: Rohit Agarwal | `virtual_key_old/integrations/libraries/langchain-js.mdx` |
| `images/libraries/cursor-portkey-model-add.png` | ocr | Employee name/handle: Thushara Shenoi | `integrations/libraries/cursor.mdx` |
| `images/libraries/cursor-portkey-model-enabled.png` | ocr | Employee name/handle: Thushara Shenoi | `integrations/libraries/cursor.mdx` |
| `images/libraries/opencode.png` | ocr | Employee name/handle: Chandeep; Employee name/handle: Naren / Naresh C | `integrations/libraries/opencode.mdx` |
| `images/llms/azure/azure-1.1.png` | ocr | Employee name/handle: Siddharth Sambharia | _unreferenced_ |
| `images/llms/azure/azure-1.2.png` | ocr | Employee name/handle: Siddharth Sambharia | `aigw/integrations/llms/azure-foundry.mdx`, `aigw/integrations/llms/azure-openai/azure-openai.mdx`, `integrations/llms/azure-foundry.mdx`, `integrations/llms/azure-openai/azure-openai.mdx` |
| `images/llms/azure/azure-1.3.png` | ocr | Employee name/handle: Siddharth Sambharia; Employee/internal tenant: Visarg | `integrations/llms/azure-foundry.mdx` |
| `images/llms/azure/azure-openai-2.png` | ocr | Employee name/handle: Siddharth Sambharia | `integrations/llms/azure-openai/azure-openai.mdx` |
| `images/llms/azure/azure-openai-4.png` | ocr | Employee name/handle: Siddharth Sambharia | `integrations/llms/azure-openai/azure-openai.mdx` |
| `images/llms/openai/vision.png` | ocr | Employee name/handle: Vrushank Vyas | `integrations/llms/openai3.mdx`, `virtual_key_old/integrations/llms/openai3.mdx` |
| `images/mcp-gateway/mcp-registry-list.png` | ocr | Employee name/handle: Devansh Dubey; Employee name/handle: Krishna Chandra; Employee name/handle: Swapnil Roy | `product/mcp-gateway/mcp-registry.mdx`, `product/mcp-gateway/quickstart.mdx` |
| `images/product/Guardrails/pii-guardrails-logs.png` | ocr | Employee name/handle: Siddharth Sambharia | `guides/use-cases/guardrail-pii-use-case.mdx` |
| `images/product/administration/create-a-workspace.png` | ocr | Employee name/handle: Siddharth Sambharia | `guides/use-cases/multi-tenant-ai-feature.mdx` |
| `images/product/administration/organisation-properites.png` | ocr | Employee name/handle: Siddharth Sambharia | `guides/use-cases/multi-tenant-ai-feature.mdx` |
| `images/product/ai-gateway/ai-20.webp` | ocr | Employee name/handle: Vrushank Vyas | `integrations/agents/agno-ai.mdx`, `integrations/agents/autogen.mdx`, `integrations/agents/crewai.mdx`, `integrations/agents/langgraph.mdx` (+9 more) |
| `images/product/ai-gateway/ai-25.png` | ocr | Employee name/handle: Akhil Menon | `product/prompt-engineering-studio/prompt-versioning.mdx`, `virtual_key_old/product/prompt-engineering-studio/prompt-versioning.mdx` |
| `images/product/ai-gateway/ai-28.avif` | ocr | Employee name/handle: Vrushank Vyas | `guides/coding-agents/skills.mdx`, `virtual_key_old/product/prompt-engineering-studio/prompt-partial.mdx` |
| `images/product/ai-gateway/ai-30.webp` | ocr | Employee name/handle: Vrushank Vyas | `virtual_key_old/product/prompt-engineering-studio/prompt-partial.mdx` |
| `images/product/ai-gateway/ai-32.gif` | ocr | Employee name/handle: Ayush Garg; Employee name/handle: Sabbyasachi Roy | `product/guardrails.mdx`, `virtual_key_old/product/guardrails.mdx` |
| `images/product/ai-gateway/mcp-remote-logs-image.png` | ocr | Employee name/handle: Siddharth Sambharia | `product/ai-gateway/remote-mcp.mdx`, `virtual_key_old/product/ai-gateway/remote-mcp.mdx` |
| `images/product/ai-gateway/saved-filters.gif` | ocr | Employee name/handle: Siva Durga | `product/observability/filters.mdx`, `virtual_key_old/product/observability/filters.mdx` |
| `images/product/audit-logs.png` | ocr | Employee name/handle: Rohit Agarwal | `product/enterprise-offering/audit-logs.mdx`, `virtual_key_old/product/enterprise-offering/audit-logs.mdx` |
| `images/product/feedback.png` | ocr | Employee name/handle: Siddharth Sambharia | `guides/prompts/llm-as-a-judge.mdx` |
| `images/product/logs-export-1.png` | ocr | Employee name/handle: Akhil Menon; Employee name/handle: Sachin Choudhary; Employee name/handle: Siva Durga | `product/observability/logs-export.mdx`, `virtual_key_old/product/observability/logs-export.mdx` |
| `images/product/logs-export-2.png` | ocr | Employee name/handle: Naren / Naresh C; Employee name/handle: Siva Durga | `product/observability/logs-export.mdx`, `virtual_key_old/product/observability/logs-export.mdx` |
| `images/product/model-catalog/default-config-model-catalog.png` | ocr | Employee name/handle: Sumedh Kotha | `integrations/libraries/github-copilot.mdx`, `integrations/libraries/langflow.mdx`, `integrations/libraries/n8n.mdx` |
| `images/product/model-catalog/model-catalog-ai-providers-list-new.png` | ocr | Employee name/handle: Naren / Naresh C | `product/model-catalog.mdx` |
| `images/product/model-catalog/model-catalog.png` | ocr | Employee name/handle: Bhismendra Mahala; Employee name/handle: Devansh Dubey | `integrations/agents/agno-ai.mdx` |
| `images/product/model-catalog/workspace-provisioning-page.png` | ocr | Employee name/handle: Naren / Naresh C | `guides/use-cases/multi-tenant-ai-feature.mdx`, `product/model-catalog/integrations.mdx` |
| `images/product/product-2.avif` | ocr | Employee name/handle: Siddharth Sambharia | `integrations/agents/agno-ai.mdx`, `integrations/agents/autogen.mdx`, `integrations/agents/crewai.mdx`, `integrations/agents/langgraph.mdx` (+14 more) |
| `images/product/product-7-1.avif` | ocr | Employee name/handle: Akhil Menon | `product/observability/logs.mdx`, `virtual_key_old/product/observability/logs.mdx` |
| `images/product/prompts/prompt-shared-with-me-screen.png` | ocr | Employee name/handle: Siddharth Sambharia | `product/prompt-engineering-studio/prompt-sharing.mdx` |
