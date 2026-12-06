# TEC Production Pipeline

## 1. Overview

The Engineering Clue (TEC) uses a structured,
human-supervised AI production pipeline to create
technically accurate engineering education videos.

The pipeline is designed to balance engineering
accuracy, production quality, resource consumption,
and operational scalability.

## 2. Production Workflow

```mermaid
flowchart TD
    A[Topic Discovery] --> B[Topic Evaluation]
    B --> C{Score >= 80}
    C -->|No| A
    C -->|Yes| D[Engineering Research]
    D --> E[Script and Storyboard]
    E --> F[Production Planning]
    F --> G[Human Authorization]
    G --> H[Asset Generation]
    H --> I[Video Assembly]
    I --> J[Independent Quality Review]
    J --> K{QC >= 85 and No Critical Errors}
    K -->|No| L[Targeted Revision]
    L --> I
    K -->|Yes| M[Human Final Approval]
    M --> N[Upload Package]
    N --> O[Publishing Authorization]
    O --> P[Scheduled Publishing]
    P --> Q[Performance Monitoring]
```

## 3. Topic Selection

Engineering topics are evaluated using:

- Engineering educational value
- Audience curiosity
- Visual demonstration potential
- Technical reliability
- Production feasibility
- Expected resource consumption

The target topic acceptance score is 80/100.

Content categories:

| Category | Target Distribution |
|---|---:|
| Hidden Engineering Design | 70% |
| Engineering What If | 30% |

## 4. Engineering Research

Before production, each topic is reviewed for:

- Fundamental engineering principles
- Relevant physical laws
- Mathematical consistency
- Real-world applications
- Potential misconceptions
- Technical limitations

The production process prioritizes accuracy over
dramatic but misleading visual effects.

## 5. Script and Storyboard

Each episode is structured around:

- Opening hook
- Engineering problem
- Physical mechanism
- Visual explanation
- Practical implication
- Final conclusion

Target output specifications:

| Parameter | Specification |
|---|---|
| Resolution | 1080 x 1920 |
| Aspect ratio | 9:16 |
| Frame rate | 30 FPS |
| Duration | 35-45 seconds |
| Narration | English |
| Primary audience | Global, primarily US |

## 6. Production Methods

TEC evaluates multiple production approaches.

### AI-Assisted Generation

- AI image and video generation
- AI narration
- Scene-based production
- Targeted regeneration

### Direct 3D Production

- Procedural 3D modeling
- Controlled engineering geometry
- Deterministic animation
- Rendering and compositing

The production method is selected according to
engineering accuracy, visual requirements,
resource efficiency, and available tools.

## 7. Resource Authorization

Paid generation requires human authorization.

Authorization includes:

- Selected generation model
- Approved generation scope
- Maximum credit consumption
- Number of generation attempts
- Approved production parameters

Unauthorized regeneration and additional spending
are prohibited by the operating policy.

## 8. Independent Quality Review

Completed videos are reviewed independently
from the production execution stage.

Review criteria include:

- Engineering correctness
- Physical behavior
- Geometry consistency
- Visual continuity
- Narration accuracy
- Subtitle accuracy
- Audio synchronization
- Encoding compatibility

Target acceptance score: 85/100.

Critical engineering errors require correction
regardless of the total quality score.

## 9. Checkpoint and Recovery

Production checkpoints are designed to preserve:

- Completed assets
- Approved scripts
- Production decisions
- Remaining tasks
- Approval records
- Resource consumption
- Deliverable references

This approach supports production continuity
across agent usage-limit resets and separate
execution sessions.

## 10. Modular Publishing Workflow

Production and publishing are separated into
independently authorized operations.

```mermaid
flowchart LR
    A[Production Session] --> B[Approved Master]
    B --> C[Minimal Handoff Package]
    C --> D[Separate Publishing Session]
    D --> E[Scheduled YouTube Publication]
```

The minimal handoff approach is designed to reduce
unnecessary context consumption during publishing.

A representative handoff package contains:

- Final MP4 video
- Cover image
- Upload metadata
- Human approval record
- File integrity information
- Scheduled publication settings

Production source files and rendering caches are
not required for the publishing stage.

## 11. Deliverable Integrity

Final deliverables may be verified using:

- Filename
- File size
- SHA-256 checksum
- Video resolution
- Frame rate
- Duration
- Audio stream properties

This reduces the risk of publishing an incorrect
or unapproved video version.

## 12. Representative Engineering Topics

| Episode | Engineering Topic |
|---|---|
| EP.001 | Tuned Mass Dampers in Skyscrapers |
| EP.002 | Rounded Aircraft Windows |
| EP.003 | Stiffness of Folded Sheet Metal |

These episodes demonstrate the project's focus on
structural mechanics, stress concentration,
engineering geometry, and physical visualization.

## 13. Performance Monitoring

The operating policy defines performance reviews at:

- 24 hours after publication
- 72 hours after publication
- 7 days after publication

Planned performance indicators include:

- Views
- Audience retention
- Average percentage viewed
- Engagement
- Subscriber growth
- Production cost per episode
- Production resource consumption

These measurements are intended to support
continuous improvement of the production pipeline.

## 14. Future Grok Integration

Potential improvements include:

- Engineering research assistance
- Automated technical validation
- Procedural 3D generation
- Production script development
- Automated deliverable verification
- Resource monitoring
- Workflow orchestration

Future integrations will be evaluated against
the existing production baseline before adoption.

## 15. Core Principle

Every production decision should be measurable,
technically defensible, resource-conscious,
and subject to human accountability.
