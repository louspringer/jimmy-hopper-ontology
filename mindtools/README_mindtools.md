# MindTools Ontology (nkllon.com base)

This package models the Mind Tools ebook as an ontology for modules, techniques, steps, inputs, outputs, examples, and references.

- Base IRI (prefix `mt:`): `https://nkllon.com/ontologies/mindtools#`
- Source: `file://MindToolsEbook.pdf`

## Files
- `mindtools.ttl`: Core OWL classes and properties.
- `mindtools-skos.ttl`: SKOS ConceptSchemes for modules and techniques.
- `mindtools-population.ttl`: Initial technique instances with steps/IO.
- `mindtools-shapes.ttl`: SHACL validation shapes.
- `mindtools-prov.ttl`: Dataset-level provenance.

## Prefixes
```
@prefix rdf:  <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@prefix owl:  <http://www.w3.org/2002/07/owl#> .
@prefix xsd:  <http://www.w3.org/2001/XMLSchema#> .
@prefix skos: <http://www.w3.org/2004/02/skos/core#> .
@prefix dcterms: <http://purl.org/dc/terms/> .
@prefix prov: <http://www.w3.org/ns/prov#> .
@prefix mt:   <https://nkllon.com/ontologies/mindtools#> .
```

## Modeling notes
- Technique steps are ordered using an RDF List object on `mt:hasStep`.
- Use `mt:requiresInput` and `mt:producesOutput` for IO.
- Cross-link techniques via `mt:relatesToTechnique` and prerequisites via `mt:hasPrerequisite`.
- Map OWL individuals to SKOS concepts with `skos:exactMatch` when needed.

## Sample SPARQL

List techniques and their modules:
```sparql
PREFIX mt: <https://nkllon.com/ontologies/mindtools#>
PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>
SELECT ?tech ?techLabel ?moduleLabel WHERE {
  ?tech a mt:Technique ;
        rdfs:label ?techLabel ;
        mt:isPartOfModule ?module .
  ?module rdfs:label ?moduleLabel .
}
ORDER BY ?moduleLabel ?techLabel
```

Techniques that produce a Gantt chart:
```sparql
PREFIX mt: <https://nkllon.com/ontologies/mindtools#>
SELECT ?tech WHERE {
  ?tech a mt:Technique ;
        mt:producesOutput mt:Output_GanttChart .
}
```

Techniques that mitigate time pressure:
```sparql
PREFIX mt: <https://nkllon.com/ontologies/mindtools#>
SELECT ?tech WHERE {
  ?tech a mt:Technique ;
        mt:mitigatesStress mt:Stress_TimePressure .
}
```

## Validation

Run SHACL (using your preferred SHACL engine) with `mindtools-shapes.ttl` against your data to ensure minimum completeness of techniques and steps.

## Extractor (optional)

`scripts/pdf_extract_mindtools.py` emits a rough TTL scaffold by heuristically identifying headings from a PDF. It does not modify files; it prints to stdout.


