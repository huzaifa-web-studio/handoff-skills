# Example: threat-model a public file upload feature

**User:** "Security review the new attachment upload before we build it."

1. `list_documents` finds the upload design and API spec; `get_document` reads limits: authenticated members, files stored and linked in comments. `get_milestone` shows milestone still todo. No code exists yet, so review is design-level and labeled as such.
2. Analyze boundaries: browser→API (auth, CSRF), API→storage (SSRF, path traversal, type sniffing), storage→workspace members (access control, malware), comments→clients (sensitive metadata exposure).
3. Findings:
   - **High (design, confirmed if spec lacks object authorization):** downloads are addressed by file URL; verify every fetch checks workspace/project authorization and object ownership. Remediation: authorize at fetch time; test cross-workspace URL access.
   - **High:** allowed content types need magic-byte verification, size limits, safe Content-Disposition and no SVG/script execution. Test polyglot files.
   - **Medium:** filenames can leak personal info in URLs/logs; sanitize and store minimal metadata. Consider malware scan for files shared with clients.
   - **Medium:** upload abuse/rate limits and quota; verify limits per grant and user.
4. Write internal doc via `create_document` with threat model and acceptance additions; keep exploit detail internal. Add checklist criteria to the upload milestone via `update_milestone` only preserving full description and with confirmation/approval as needed. If scanning/redesign is beyond agreed scope, create a change request. Do not claim the design is secure or tests passed.
