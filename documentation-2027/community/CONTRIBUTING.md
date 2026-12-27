# MARS CITY - Contribution and Software Engineering Guidelines

**Mars Planet Technologies | Rev. 1.1 | 27 December 2026**

[GitHub repository](https://github.com/marscity/mars_city) · [Research documentation](https://marscity.readthedocs.io/projects/research/en/latest/)

## 1. Scope and participation

MARS CITY is a research and technology programme coordinated by Mars Planet Technologies. We welcome researchers, engineers, software developers, educators, analog mission teams and industrial partners working on Earth, orbital, lunar and Martian research environments.

Propose software, documentation, reproducible experiments, simulation scenarios, engineering interfaces, approved datasets, mission records, original photographs or improvements to the research framework. A contribution does not imply affiliation, endorsement, project membership, clinical approval or flight readiness.

The programme evolves through research, engineering, simulation and field testing. Contributions should support its development objectives and be coordinated with the maintainers so that work can be integrated, tested and documented as it progresses.

## 2. Contribution workflow

Search existing issues and documents before starting. Open a GitHub issue with the research objective, affected document or component, expected benefit, evidence and proposed acceptance criteria. Discuss major architectural changes or new dependencies before implementation.

Fork the repository or create a permitted working branch. Use focused commits with descriptive messages; avoid unrelated formatting changes, unrelated changes to existing records or committing generated build products. Open a pull request against the agreed target branch and link the relevant issue.

In the pull request, summarize changes, describe testing and results, list known limitations and risks, disclose licenses and attribution, and state whether data, personal information or external dependencies are involved. Include screenshots for visual changes when useful.

Maintainers review scientific accuracy, scope, reproducibility, safety, security and rights. Respond to feedback and update the change before acceptance. A submitted contribution is not approved until a maintainer merges it.

## 3. Software engineering and documentation

Use readable names, modular design, explicit interfaces and documented inputs, outputs, units, error behavior and assumptions. Prefer reproducible dependencies, small reviewable changes, appropriate tests and backward-compatible changes where feasible.

Provide installation and minimal usage instructions; specify operating system, runtime, dependencies, version or commit, and test environment. New functionality should include relevant automated tests or a documented verification procedure. Include failure and boundary cases where relevant.

For public research documentation use English, stable document IDs and links, precise terminology, captions and traceable references (DOI or source URL where available). Clearly separate observed evidence, simulated results, assumptions and proposed work. Preserve original image files and credit; use accessible text alternatives.

For documentation changes, install the declared requirements and run a warning-strict Sphinx build from the repository root. Check the rendered navigation, figures, references and downloads. Report actual results rather than claiming unrun tests.

```bash
python -m pip install -r documentation-2027/requirements.txt
python -m sphinx -W --keep-going -b html documentation-2027 _build/html
```

## 4. Research evidence and validation

Describe the research question, experimental setup, configuration, date, place (where publishable), instruments, calibration, units, controls, methods, version, uncertainty and limitations. Report negative or inconclusive results as well as positive findings.

Label outputs clearly as concept, simulation, prototype, test observation or validated result. Earth analog experiments reproduce selected conditions only; use destination-specific requirements and independent validation. Never claim operational, clinical or spaceflight qualification from an unverified analog or simulation.

Submit datasets with a data dictionary, source, permissible reuse, methods and persistent identifier when appropriate. For larger approved datasets, deposit them in an appropriate repository and provide a stable link rather than committing large files.

## 5. Ethics, safety, security and privacy

Human or animal research requires the appropriate ethics review and approvals before activity and publication. Use approved protocols, qualified supervision, consent where applicable and safeguards suited to the activity. Do not treat this repository as medical advice, operational authorization or safety certification.

Do not post personal or pseudonymized health data, identifiable participant records, private location details, confidential information, credentials, API keys, security-sensitive configurations or restricted technical material in public issues, pull requests or commits. Share only synthetic or genuinely anonymized data following disclosure-risk review.

Report suspected vulnerabilities or accidental disclosures privately to the responsible maintainers through an approved private channel; do not publish exploit details or secrets. Stop and seek review if the appropriate route or permissions are unclear.

## 6. Intellectual property and attribution

Contribute only material you are authorized to share. Identify authors, source, date, applicable license and any third-party restrictions. Respect applicable licence terms and retain copyright notices and attribution. Do not assume one license applies to every document, image, dataset or external dependency.

Before adding new material, confirm the applicable license with maintainers and rights holders. Do not change the licence of existing material without authorization, upload proprietary assets, transfer rights you do not own or claim authorship of another contributor’s work. For publication and partner names, use correct citations and approved acknowledgements.

## 7. Pre-submission checklist

- [ ] Issue and target branch agreed; scope and acceptance criteria clear.
- [ ] Source, rights, attribution and provenance recorded; confidential and personal data excluded.
- [ ] Documentation, tests or verification evidence supplied; limitations and safety implications identified.
- [ ] Pull request reviewed by the responsible maintainer before publication. Be respectful, constructive and evidence-led in all collaboration.

These guidelines apply throughout the development of MARS CITY and will be updated as the programme evolves. Specific research protocols, data access, partner arrangements and licensing decisions require separate review.

{download}`Download the Contribution Guidelines (PDF) <../assets/governance/MARS_CITY_Contribution_Guidelines_Rev1.1.pdf>`
