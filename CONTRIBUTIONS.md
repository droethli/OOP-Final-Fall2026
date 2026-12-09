# Colorado Trail Guide — Team Contributions

Colorado Mesa University — Object-Oriented Programming and Design Patterns, Fall 2026

## Team Members

| GitHub Username | Documented Responsibilities |
| --- | --- |
| [eggnox](https://github.com/eggnox) (Danell) | Application development, trail data integration, testing, code quality, Docker, CI/CD, project management, API documentation, and final documentation |
| [droethli](https://github.com/droethli) (David Roethlisberger) | Initial application, domain models, repositories, catalog and sorting strategies, UML architecture, AWS endpoint documentation, and abstract |
| [arierson](https://github.com/arierson) (Anika Rierson) | Abstract contribution; additional technical responsibilities pending verification |

## Individual Contributions

The following references come from Git commit history through the issue #10 merge on December 8, 2026.

Individual contributions are documented using implementation commits, test modules, branches, pull requests, documentation, and project evidence.

Commit counts alone are not a measurement of effort or individual grades.

## eggnox — Danell

### Application Development

- Implemented the TrailFactory class and validation logic.
- Integrated real COTREX GIS trail segment data.
- Integrated 26 sourced complete hiking routes.
- Implemented repository adapters.
- Implemented the combined repository.
- Developed tests for catalog behavior and sorting strategies.
- Improved application validation and error handling.

### Testing and Code Quality

- Implemented unit tests for application components.
- Implemented Hypothesis property-based testing.
- Implemented mocking and patching.
- Cross-tested classes originally implemented by droethli.
- Implemented Factory validation tests.
- Implemented repository validation tests.
- Implemented application initialization tests.
- Implemented application entry-point tests.
- Achieved verified 100% statement coverage.
- Configured Mypy, Flake8, and Bandit.
- Added automated testing and quality verification evidence.

### Docker and CI/CD

- Expanded the Makefile with automated quality targets.
- Integrated the official course Docker container.
- Implemented Docker smoke testing.
- Implemented the GitHub Actions CI/CD pipeline.
- Documented Docker environments and automated checks.
- Captured successful CI/CD verification evidence.

### Project Management and Documentation

- Documented team responsibilities.
- Created and maintained project management evidence.
- Documented the GitHub Projects workflow.
- Linked the collaborative Kanban board.
- Updated the root project README.
- Updated the application README.
- Added AWS application screenshots.
- Created comprehensive API documentation.
- Updated the 4+1 architectural README.
- Integrated architecture and API references into project documentation.
- Updated testing and individual contribution records.

### Commit Evidence

| Contribution | Representative Commits |
| --- | --- |
| TrailFactory and validation | `519a56f`, `2b650fd`, `d1e0d1f`, `8b6469e` |
| Catalog and sorting tests | `ebf825b`, `893bf7b`, `66a8bcf` |
| COTREX integration, complete routes, adapters, and combined repository | `2b0b208` |
| Project management, Kanban, and collaboration evidence | `dc5434a`, `e4978c7`, `6e465c0`, `8dc5c56` |
| Hypothesis and mocking | `5eaa200`, `94ca11a` |
| Advanced testing documentation and evidence | `4f0f3b7`, `e634ba3` |
| Coverage configuration | `465429f` |
| Factory validation testing | `6206193` |
| Repository validation testing | `8638d1c` |
| Flask initialization testing | `eed18fa` |
| Application entry-point testing | `e9303f3` |
| Mypy and static type checking | `676b9de` |
| Flake8 and PEP 8 compliance | `3a81ab6` |
| Bandit security analysis | `7faecfe` |
| Code quality documentation and evidence | `9241f77`, `c59c779` |
| Expanded Makefile | `8c6b2b6` |
| Official course Docker container | `e5f6153` |
| Docker smoke testing | `f29c29b` |
| GitHub Actions CI/CD | `00239c1`, `6d31aa1` |
| Docker and CI/CD documentation | `52c4cc9` |
| Docker and CI/CD verification evidence | `899d02d`, `2b9eafa` |
| Final project README | `9ac01d5` |
| Application README | `6f31275` |
| AWS application screenshots | `9e03be7` |
| API documentation | `5a76753` |
| Architectural documentation | `4d48002` |
| Updated application documentation | `5b2c254` |
| Architecture and API integration | `12458e6` |

### Representative Development Branches

- `feature/1-trail-factory`
- `feature/cotrex-integration`
- `test/3-trail-service`
- `phase/2/issue/6`
- `phase/2/issue/6-board-link`
- `phase/3/issue/7`
- `phase/4/issue/8`
- `phase/5/issue/9`
- `phase/2/issue/10`
- `phase/2/issue/11`

### Pull Request Evidence

[Pull Request #25 — Complete 4+1 Architecture and API Documentation](https://github.com/droethli/OOP-Final-Fall2026/pull/25)

Additional development evidence is available through the repository's commit history and merged pull requests.

## droethli — David Roethlisberger

### Application Development

- Created the initial project repository.
- Developed the original Flask application.
- Implemented the initial domain models.
- Implemented the repository abstraction and sample JSON repository.
- Implemented the catalog service.
- Implemented the original sorting strategies.
- Developed the initial application templates and CSS.
- Created the initial Flask application test module.

### Architecture and Documentation

- Contributed to the project abstract.
- Added the final project requirements.
- Created PlantUML architectural sources.
- Created rendered 4+1 architectural diagrams.
- Updated architectural views to reflect the current application.
- Improved the developmental UML layout.
- Documented AWS endpoint information.

### Commit Evidence

| Contribution | Representative Commits |
| --- | --- |
| Initial project repository | `f8566b6` |
| Initial project ideas | `103726d`, `47a3e51` |
| Abstract development | `b44c10a`, `d700307`, `201bddb`, `0e5b22e`, `587539b` |
| Final project requirements | `596e7fe` |
| Original Flask application and domain models | `9ed7d45` |
| Repository abstraction, service layer, sorting strategies, and initial tests | `9ed7d45` |
| Rendered architectural views | `5cee93c` |
| PlantUML source code | `a723f8c` |
| Updated architectural views | `bca8fe3` |
| Developmental UML organization | `4bc2032` |
| AWS endpoint information | `fb90e12` |

### Individual Testing

Verified class modules:

- `trailguide/models.py`
- `trailguide/repository.py`
- `trailguide/service.py`

Verified test module:

- `tests/test_app.py`

Cross-testing another team member's class remains pending verification.

Deployment operation and individual branch ownership should also be confirmed where required for grading.

## arierson — Anika Rierson

### Documented Contributions

- Contributed to the project abstract.

### Commit Evidence

| Contribution | Representative Commit |
| --- | --- |
| Updated project abstract | `4f4e96c` |

Additional technical work, class implementation, test modules, cross-testing, and individual branch ownership remain pending verification.

This record does not assert that no work was performed outside the reviewed Git history.

## Individual Technical Requirements

Each team member is responsible for implementing a class module, implementing a test module, and testing another team member's class.

| Team Member | Class Module | Test Module | Cross-Testing Another Member's Class |
| --- | --- | --- | --- |
| eggnox | Verified | Verified | Verified — droethli's catalog and sorting classes |
| droethli | Verified | Verified | Pending verification |
| arierson | Pending verification | Pending verification | Pending verification |

Detailed individual testing contributions and commit evidence are available in [TESTING.md](colorado-trail-guide/TESTING.md).

Every member is responsible for personally completing and documenting outstanding individual requirements.

## GitHub Project Management

The team uses GitHub Issues, GitHub Projects, development branches, commits, and pull requests to manage collaborative development.

### Kanban Board

[Colorado Trail Guide Kanban Board](https://github.com/users/eggnox/projects/1)

The project board organizes work into:

- Backlog
- Ready
- In Progress
- In Review
- Done

![Kanban Board](screenshots/kanban-board.png)

### Collaboration Evidence

- [Repository Collaborators](screenshots/project-collaborators.png)
- [Issue Tracking](screenshots/project-issues.png)
- [Project Management Evidence](screenshots/project-management-issue.png)

## Development Workflow

1. Create a GitHub issue describing a development task.
2. Assign the issue to the responsible team member.
3. Move the issue to the appropriate Kanban board column.
4. Create an issue-specific development branch.
5. Implement and test the required changes.
6. Commit changes incrementally.
7. Push the branch to GitHub.
8. Open a pull request.
9. Review changes and verify automated quality checks.
10. Merge approved changes into the main branch.
11. Close completed issues and update the Kanban board.

### Branch Naming

Development branches use descriptive names associated with features, development phases, or GitHub issue numbers.

Examples:

```text
feature/1-trail-factory
feature/cotrex-integration
test/3-trail-service
phase/3/issue/7
phase/4/issue/8
phase/5/issue/9
phase/2/issue/10
phase/2/issue/11
```

### Commit Naming

Commit messages describe the purpose of each change.

Examples:

```text
Creating factory class (OOP style) Pt1
Add TrailCatalog unit tests
Phase 3: Add Hypothesis property-based tests
Phase 5: Implement GitHub Actions CI/CD pipeline
docs: add comprehensive API documentation
docs: finalize 4+1 architectural documentation
```

## Automated Quality Verification

The application uses GitHub Actions to automate quality checks before changes are merged.

The verified quality-check results on December 8, 2026 were:

| Quality Check | Result |
| --- | --- |
| Automated tests | 53 passed |
| Statement coverage | 100% |
| Statements covered | 263/263 |
| Mypy | Passed |
| Flake8 | Passed |
| Bandit application scan | Passed |
| Python compilation | Passed |

![Final Quality Verification](screenshots/final-quality-checks.png)

Additional evidence:

- [Statement Coverage](screenshots/coverage-100.png)
- [Automated Tests](screenshots/unit-tests-53.png)
- [Successful CI/CD](screenshots/cicd-success.png)
- [Pull Request Checks](screenshots/cicd-pull-request-checks.png)
- [Docker Quality Checks](screenshots/docker-quality-checks.png)

## Final Responsibilities and Status

| Issue | Responsibility | Documented Status |
| --- | --- | --- |
| #6 | Software project management and contributions | Contribution records updated; team verification and board updates remain |
| #7 | Advanced unit testing, Hypothesis, and mocking | 53 tests and 100% statement coverage verified; remaining individual requirements pending |
| #8 | Coverage and code quality | Automated quality checks verified |
| #9 | Docker, Makefile, and CI/CD | Implemented and documented |
| #10 | 4+1 architecture and API documentation | Pull request #25 merged |
| #11 | Final README and abstract | README changes merged; confirm final abstract and grading details |
| #12 | Testing and application evidence | Screenshots and final test evidence captured; confirm final upload |
| #13 | Final presentation | Team to verify |
| #14 | Repository security and public access | Pending security remediation and verification |
| #15 | Self-grading and final deliverables | Team to complete and verify |

Issue statuses and assignments should be updated against the live project board before final submission.

No unverified work should be marked complete.

## Related Documentation

| Document | Description |
| --- | --- |
| [Root README](README.md) | Project overview and final deliverables |
| [Project Abstract](abstract.txt) | Project purpose and design |
| [Application Documentation](colorado-trail-guide/README.md) | Application structure and usage |
| [API Documentation](colorado-trail-guide/API.md) | Public classes and application interfaces |
| [4+1 Architecture](4+1/README.md) | Architectural views and design patterns |
| [Testing Documentation](colorado-trail-guide/TESTING.md) | Individual testing and cross-testing evidence |
| [Code Quality](colorado-trail-guide/QUALITY.md) | Coverage and static analysis |
| [Docker and CI/CD](colorado-trail-guide/CI-CD.md) | Automated build and quality-check infrastructure |
