name: Feature request
about: Request a change to the OSINT Grid
title: ""
labels: enhancement
assignees: ""
body:
  - type: textarea
    id: problem
    attributes:
      label: What needs to change?
      description: Describe the problem you ran into or the task you cannot do.
      placeholder: Explain what you were trying to do.
    validations:
      required: true

  - type: textarea
    id: request
    attributes:
      label: What should the tool do?
      description: Describe the change you want.
      placeholder: State the expected behavior.
    validations:
      required: true

  - type: textarea
    id: alternatives
    attributes:
      label: Other ways you tried
      description: Add any workaround or alternative you considered.
      placeholder: Optional.
    validations:
      required: false

  - type: textarea
    id: additional
    attributes:
      label: References
      description: Add source URLs, examples, or other details.
      placeholder: Optional.
    validations:
      required: false
