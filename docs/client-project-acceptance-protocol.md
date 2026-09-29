# Client Project Acceptance Protocol

This is a tool-agnostic protocol for client projects. It abstracts recurring resource, runtime, device, and visual acceptance problems without exposing any company or project data.

## Four-layer loop

### Resource layer

- Confirm path, name, mapping, count, dimensions, and original proportion.
- Confirm the resource is included in the build or candidate, not only present on disk.
- Check duplicate, stale, unused, and old-version resources.

### Display layer

- Record the display node, container, constraints, size, scaling mode, and text bounds.
- Treat source nodes as insufficient proof of visibility or usability.
- Keep phone and tablet baseline parameters independent.
- Check safe areas, clipping, button bounds, scrolling regions, and close-entry positions.

### Runtime layer

- Exercise the real entry path and state transitions.
- Confirm data reaches the screen and actions are usable.
- Check re-entry, repeated actions, refresh, offline or degraded paths, and state cleanup.

### Evidence layer

- Bind every screenshot or log to candidate ID, version, device, orientation, page, and time.
- Separate automated, runtime, device, visual, and human evidence.
- Mark unavailable checks `blocked` or `not-proven`.
- Re-run visual acceptance after formal resources replace placeholders; old conclusions do not transfer automatically.

## Common false equivalences

File existence, source compilation, node existence, and automated tests are prerequisites, not substitutes for a real device or visual acceptance.
