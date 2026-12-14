# Contributing

Thanks for your interest. This repository is maintained by a solo maintainer;
issues and pull requests are welcome.

## Reporting issues

Use the issue templates. For a broken skill, include the skill name, the agent
you ran it with (Codex / Claude Code / other), and what you expected vs. what
happened.

## Adding or improving a skill

1. Each installable skill lives in `skills/<skill-name>/` with a `SKILL.md`
   entry point (front matter: `name`, `description`) and, where applicable, a
   `manifest.json`.
2. Keep skills self-contained: no absolute paths from your machine, no account
   names, no credentials. Use placeholders such as `<your-account>` or
   environment variables.
3. Third-party material must keep its upstream license and attribution, and be
   registered in `agents-skills/THIRD_PARTY_SKILLS.md`.
4. Run the validation script before opening a PR:

   ```bash
   python3 scripts/validate_agent_skills.py
   ```

5. Use conventional commit messages (`feat:`, `fix:`, `docs:`) in English.

## Language

Most skill content is in Chinese, serving Chinese-speaking agent users.
English summaries in README files are appreciated for new skills.
