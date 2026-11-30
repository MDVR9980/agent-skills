# MDVR Agent Skills

Reusable, research-oriented instructions for AI agents, with an emphasis on practical workflows, reproducibility, and quality assurance.

![Status](https://img.shields.io/badge/status-initial_release-blue)
![Skills](https://img.shields.io/badge/skills-1-brightgreen)
![License](https://img.shields.io/badge/license-MIT-green)

## Skill catalog

| Skill | Description | Status |
| --- | --- | --- |
| [Persian Academic Word](skills/persian-academic-word/SKILL.md) | Edit and validate Persian academic DOCX files with RTL typography, native Word fields, evidence-based citations, and print-safe layout. | Initial release |

## Usage

For agents supporting the [Agent Skills format](https://agentskills.io/specification), copy the `skills/persian-academic-word` directory into the skill location documented by your agent. For other assistants, provide `SKILL.md` and its referenced files alongside your document. A DOCX editing environment is required for actual file modifications; the instructions alone do not edit files.

Example: "Apply the persian-academic-word skill to my proposal. Preserve all scientific content and return an editable DOCX with a validation report."

## Principles

- Preserve user content and editable document structures.
- Verify sources instead of inventing citations or results.
- Check RTL numbering, captions, fields and physical page bounds.
- Report tool limitations and distinguish proposed research from completed work.
- Never publish private manuscripts, credentials, personal data or proprietary fonts.

## Roadmap

Potential future skills: literature review, academic diagrams, research experiment design, multi-agent evaluation. These are planned, not implemented.

## Contributing

Open an issue with a reproducible example using synthetic or anonymized data. For a new skill, provide a matching folder name and SKILL.md frontmatter, focused instructions, references and test cases.

## License

MIT. See [LICENSE](LICENSE). Third-party fonts, manuscripts and tools are not included or relicensed.
