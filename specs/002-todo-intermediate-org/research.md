# Research Findings: Todo App – Intermediate Level (Organization & Usability)

## Decision: Task Model Extension
**Rationale**: Extending the existing Task dataclass is the most efficient approach to maintain backward compatibility while adding new features. Adding due_date, priority, and tags fields directly to the existing model keeps the architecture simple and follows the progressive evolution principle.

**Alternatives considered**:
- Separate metadata model: Would add complexity without clear benefits
- Dictionary-based extension: Would lose type safety and IDE support

## Decision: Date Format and Validation
**Rationale**: Using the ISO 8601 format (YYYY-MM-DD) provides clear, unambiguous date representation that's easily parsed by Python's datetime module. This format is internationally recognized and prevents confusion between different regional date formats.

**Alternatives considered**:
- Multiple format support: Would increase complexity significantly
- Custom format: Would be less standard and potentially confusing

## Decision: Priority Representation
**Rationale**: Using string literals "High", "Medium", "Low" provides clear, self-documenting values that are easy for users to understand and for developers to work with. This approach avoids the complexity of enums while maintaining clear constraints.

**Alternatives considered**:
- Integer values (1-3): Less readable and self-documenting
- Custom enum: More complex than needed for this use case

## Decision: Tags Implementation
**Rationale**: Using a list of strings for tags provides flexibility while maintaining simplicity. This approach allows for multiple tags per task and enables easy searching and filtering.

**Alternatives considered**:
- Single string with delimiter: Would complicate searching and filtering
- Set instead of list: Would prevent duplicate tags but might be unnecessarily restrictive

## Decision: Search Algorithm
**Rationale**: Implementing a simple substring search across title, description, and tags provides good usability without excessive complexity. This approach is intuitive for users and performs well for the expected scale.

**Alternatives considered**:
- Full-text search engine: Would be overkill for this application size
- Regex-based search: Would be more complex and potentially confusing for users

## Decision: Sorting Implementation
**Rationale**: Implementing multiple sort options with a single active sort at a time provides good functionality while keeping the UI simple. Users can choose the most relevant sorting method for their current needs.

**Alternatives considered**:
- Multi-level sorting: Would add complexity to both implementation and UI
- Default sorting only: Would provide less flexibility to users