# Jimmy Hopper Vocal Ontology & Extreme Vocal Range (EVRO) Base

This repo / gist contains an ontology-driven exploration of **Jimmy Hopper** as an extreme-range vocal artist, anchored in a comparison with **Minnie Riperton** and generalized into a reusable **Extreme Vocal Range Ontology (EVRO)**.

## Files

- `jimmy-hopper.ttl`  
  Core domain ontology for:
  - `jh:JimmyHopper` and `jh:MinnieRiperton`
  - Five-octave range profiles
  - Range shape profiles (top-heavy vs balanced)
  - Stage persona, genres, awards
  - Audience impact and comparison profile

- `jimmy-hopper-prov.ttl`  
  PROV metadata:
  - `prov:Activity` describing ontology creation
  - Attribution to **Lou Springer** and an assistant agent
  - Link back to the conversation thread as source context

- `jimmy-hopper-shapes.ttl`  
  SHACL shapes for:
  - Basic structural validation of `VocalArtist`, `VocalRangeProfile`, `RangeShapeProfile`,
    `StagePersona`, `AwardsProfile`, `AudienceImpactProfile`, and `ComparisonProfile`.
  - Ensuring constraints like:
    - Exactly one range profile per artist
    - Range span between 1 and 6 octaves
    - At least one register and implication dimension per range

- `evro.ttl`  
  Base **Extreme Vocal Range Ontology (EVRO)**:
  - Generic classes (`ExtremeVocalArtist`, `VocalRange`, `RangeMeasurement`,
    `RangeShape`, `PhysiologicalProfile`, `PerformanceContext`, `Comparison`,
    `ImplicationDimension`)
  - Generic properties (`spanInOctaves`, `lowestNote`, `highestNote`,
    `measurementMethod`, `measurementReliability`, etc.)
  - Reusable range-shape individuals (`TopHeavyShape`, `BalancedShape`, `BottomHeavyShape`)

- `collaboration.ttl`  
  Collaboration metadata:
  - Human collaborators (Lou, Arnold)
  - LLM contributors (The Beasts)
  - Project-level provenance for the Jimmy Hopper activity

- `meme-vocabulary.ttl`  
  Memetic vocabulary and evolution:
  - Memes as Ubiquitous Language
  - Core nkllon memes and Arnold-inspired memes
  - Meme evolution events and SHACL completeness

- `prompts/exploratory-guidance.md`  
  LLM guidance prompt for ontology refinement and extension.

- `ONBOARDING_FOR_ARNOLD.md`  
  Orientation guide for Arnold Wipple.

- `beasts_lora.md`  
  Conceptual LoRA describing The Beasts multi-agent ensemble.

- `cursor_agent_prompt_for_arnold.md`  
  Cursor IDE agent prompt tailored for Arnold’s workflow.

## Usage

### Load into a triplestore or reasoner

1. Load `evro.ttl` first as the base schema.
2. Load `jimmy-hopper.ttl` as a specialized module.
3. Load `collaboration.ttl`, `jimmy-hopper-prov.ttl`, and `jimmy-hopper-shapes.ttl` as separate graphs
   (e.g., `GRAPH <collab>`, `GRAPH <prov>`, `GRAPH <shapes>`).

You can then:

- Run SHACL validation over the data graph (`jimmy-hopper.ttl`) using
  `jimmy-hopper-shapes.ttl`.
- Execute SPARQL queries to:
  - List all extreme-range artists and their span in octaves
  - Compare range shape and register usage between artists
  - Filter by implication dimensions (technical, physiological, artistic, etc.)

### Extending to Other Artists

To add another extreme-range singer (e.g., Dimash, Mariah Carey):

1. Create a new `VocalArtist` individual (either in `jh:` or a new namespace).
2. Attach a `VocalRangeProfile` or `VocalRange` instance:
   - Set `rangeSpanOctaves`
   - Attach a `RangeShapeProfile` or `RangeShape`
   - Link to relevant `VocalRegister` instances
3. Optionally:
   - Add a `ComparisonProfile` / `evro:Comparison` linking them to Hopper or Riperton.
   - Add a `PhysiologicalProfile` if you want to reason about anatomy.

### LLM / Agent Workflow

- Use `prompts/exploratory-guidance.md` as a starting directive for an LLM agent.
- Ask the agent to:
  - Critique the modeling choices
  - Add new artists
  - Propose additional shapes or reasoning rules
  - Generate domain-specific docs (articles, diagrams, etc.) tied back to the ontology

This repo is meant as both:
- A **concrete case study** (Jimmy Hopper vs Minnie Riperton), and  
- A **launch pad** for a more general EVRO covering many extreme-range singers.
