# OCTOPUS ON WHEELS
## A hellishly difficult SVG creative coding and comprehensive reasoning challenge

Design, implement, and deliver from scratch a creative coding work with exceptional artistic expression, complex kinematics, strong mechanical consistency, and real-time interaction:

**An octopus with eight independent arms, riding a bicycle realistically, continuously, and naturally.**

This is an extreme test of your capabilities, combining mathematical reasoning, spatial understanding, biological structure, mechanical transmission, inverse kinematics, real-time dynamics, procedural animation, software engineering, visual aesthetics, and autonomous correction.

Do not avoid difficulties, reduce complexity, or make an ordinary technical demo. Show what you are capable of, not merely the minimum.

---

## 01 | Absolute technical constraint: SVG ONLY

Non-negotiable requirements:

- Deliver one complete, standalone HTML file that runs directly in a modern browser.
- Use only HTML, CSS, inline SVG, and vanilla JavaScript.
- **SVG must be the sole visual rendering method for the entire work.**
- Render all scenes, characters, mechanical parts, backgrounds, materials, shadows, lighting, particles, UI, text, charts, and debugging information through SVG.
- HTML is only a container for SVG and program logic. CSS is only for layout, SVG styling, and necessary attribute animation.
- JavaScript may perform mathematics, dynamics simulation, constraint solving, procedural geometry generation, and SVG DOM updates.

Strictly prohibited:

- Canvas, including OffscreenCanvas; WebGL, WebGPU, GLSL; CSS Paint Worklet.
- SVG foreignObject; SVG image, feImage, and other external or embedded image references.
- Visual UI drawn by HTML elements.
- Raster images embedded through Base64 or data URLs; video, prerendered frame sequences, and textures.
- External assets, fonts, third-party libraries or frameworks, and image generation models.
- Using SVG as a wrapper for visuals actually rendered by another method.

Every visible element must be produced by real SVG elements, paths, geometric transforms, gradients, filters, masks, clipping, or related native mechanisms.

JavaScript may generate SVG paths dynamically and implement custom 3D mathematical projection, soft-body kinematics, or depth sorting, but final rendering must be entirely SVG. The whole work must run offline.

**Do not reduce biological, mechanical, animation, or visual complexity because of SVG constraints.**

---

## 02 | Bicycle mechanics and drivetrain

The bicycle must have a complete, clear, mechanically coherent structure, including at least:

- Frame and front fork; left and right handlebars and steering assembly.
- Saddle and seatpost; front and rear tires, hubs, and spokes.
- Left and right cranks and independent pedals; chainring, chain, and rear sprocket/freewheel.
- Braking mechanism.

Establish a real, unified drivetrain relationship.

### Cranks and pedals

1. Left and right cranks must maintain an exact 180° phase difference.
2. Pedals orbit the crank axis.
3. Pedals must also rotate and flip independently about their own axes.
4. Local pedal orientation must coordinate with the octopus's grip.
5. At top, bottom, and front/rear dead centers, no abrupt pedal orientation changes or arm teleportation may occur.

### Chain and wheels

1. Establish a real transmission ratio from chainring and rear sprocket tooth counts.
2. Cadence, chainring rotation, chain linear velocity, rear sprocket rotation, and rear-wheel rotation must be mutually consistent.
3. The chain must travel along a correct closed path.
4. Chain links must move continuously around both sprockets.
5. Do not substitute independently rotating decorative graphics for a drivetrain.
6. The drivetrain must change state reasonably during pedaling, coasting, and braking.
7. Front and rear wheel speeds must match road displacement and turning trajectories, avoiding meaningless slipping.

### Steering and balance

1. Handlebar angle, fork direction, bicycle lean, and trajectory must be linked.
2. During turning, consider the relationship among speed, turn radius, and lean angle.
3. Starting, low-speed riding, high-speed riding, and braking must exhibit reasonably different dynamic poses.
4. Correctly handle occlusion among near/far mechanical parts, chain, cranks, pedals, and arms.

All mechanical animations must be driven by shared motion state.

---

## 03 | Octopus biological structure

The octopus must have exactly eight independent arms. Do not add, remove, hide, merge, or duplicate arms to evade difficulty.

Every arm must have:

- An independent ID and explicit function.
- A biologically plausible root attachment.
- Continuous length, curvature, and thickness variation.
- A soft form with muscular support; natural bending, extension, contraction, and twisting.
- Suckers distributed continuously along its ventral surface.
- Sucker visibility, perspective, and occlusion that vary with local orientation.
- Correct spatial relations with other arms and bicycle parts.

Arms must have real visual volume, not just rounded strokes or simple sine curves.

Choose or design a suitable soft-body kinematic method: continuous skeletal chains, splines and curvature constraints, inverse kinematics, FABRIK, position-based dynamics, approximate muscular hydrostats, or a custom solver. These are optional examples, not prescribed approaches.

The head, eyes, body, and arm roots must form a unified organism with natural deformation, inertia, and vitality.

---

## 04 | Eight-arm coordination: the core challenge

All eight arms must participate in meaningful riding behavior.

Minimum allocation:

- Two arms grip and control the left and right handlebars and steer.
- Two arms pedal and exert force on the respective left and right pedals.
- At least two arms support the body, stabilize it, and regulate its center of gravity.
- The remaining two must have explicit, observable functions related to riding state, invented by you.

Dynamic role changes are allowed if state transitions and contacts are reasonable.

### Mandatory requirements for pedaling arms

Pedaling arms must precisely track their pedals' real-time positions and orientations. Solve:

1. Continuous motion through a full 360° crank cycle.
2. Synchronized tip twisting when a pedal flips independently.
3. Actual contact between arm tips/suckers and pedal surfaces.
4. Phase coordination between the left and right pedaling arms.
5. Continuous constraints on arm length and curvature.
6. Natural propagation of deformation from root to tip.
7. Adaptation to different cadences.
8. The relationship among active force, crank rotation, and body feedback.

Pedal and arm motion must not be driven by unrelated animation timelines. Couple them through a unified mechanical state and kinematic constraint system.

### Contact and collision

Avoid as far as possible:

- Arms passing through tires, spokes, frame, or chain; arms penetrating one another.
- Abrupt folding near pedal dead centers; tips losing grip targets.
- Unreasonable stretching, teleportation, or abrupt curvature changes.
- Sucker orientation inconsistent with contact surfaces.
- The body floating above the saddle.
- Abrupt depth switches between foreground and background.

If using approximate collision handling, provide reasonable proxy geometry, constraints, and error detection. Do not conceal unresolved kinematic problems through occlusion, camera cropping, motion blur, or a smaller subject.

---

## 05 | Real-time dynamics and continuous interaction

Build a unified simulation time, motion state, and constraint-solving system.

Handle the following riding states in real time: stationary, starting, low speed, steady riding, acceleration, high-speed pedaling, inertial coasting after pedaling stops, braking, complete stop, left/right steering, and uneven roads.

Users must be able to control pedaling effort or target cadence, riding speed, steering, and braking in real time.

Transitions must be continuous. Do not implement independent prerecorded clips that cannot transition naturally.

Consider reasonable approximations for wheel rolling constraints, velocity and acceleration, cadence and gear ratio, rolling resistance, inertia, braking force, turning radius, lean angle, body center-of-gravity changes, arm flexibility and inertial lag, and road height variation with riding feedback.

Industrial-grade rigid-body or fluid simulation is not required, but approximations must be internally consistent and visually convincing.

Keep simulation as independent of rendering frame rate as possible. Pausing, resuming, and sudden frame-rate drops must not cause catastrophic state jumps.

---

## 06 | Spatial representation and SVG rendering

Despite SVG-only rendering, establish convincing spatial structure. Do not use a completely fixed flat side view to conceal near/far arms, pedals, or spatial relationships.

Provide at least:

- A primary view with excellent artistic composition.
- An auxiliary inspection view for near/far pedal-arm relationships.

Custom pseudo-3D or 3D mathematical projection into SVG is allowed. Continuous depth sorting, path-level occlusion, procedural perspective, multilayer geometry, approximate surface/volume lighting, moving projections/contact shadows, and spatial changes in arm/sucker orientation are encouraged.

View changes must not switch to unrelated animations. All views must share the same mechanical and biological state.

---

## 07 | Exceptional visual artistry

You have full artistic freedom: style, world, riding environment, palette, materials, lighting, camera language, narrative atmosphere, and UI.

The final work must have strong visual identity; excellent composition and focal hierarchy; coherent, refined color; convincing spatial layering; subtle character expression; lively soft-body motion; reasonable, refined mechanical details; coherent dynamic lighting; environmental parallax with a real sense of speed; and a distinctive original visual language.

Do not simply combine a generic cartoon octopus, bicycle, and gradient background. Do not hide weak subject design with cheap sci-fi panels, glowing lines, or particles.

Normal display mode should feel like collectible, exhibition-worthy creative coding art — not an ordinary web animation, but a work capable of standing alone in a leading digital art or creative coding exhibition.

**Artistic expression and engineering complexity are equally important.**

---

## 08 | Technical inspection and kinematic debugging

In addition to the artistic mode, provide a complete real-time interactive technical inspection mode. All debug graphics, text, and UI must also use SVG.

Display at least:

- All eight arm IDs, current roles, bones or kinematic control points, target and actual tip positions, curvature and stretch/contraction.
- Pedal position, orientation and local axes; real-time crank angle and left/right phase difference.
- Pedal contact position and orientation errors.
- Current cadence, gear ratio, chain linear velocity, front/rear wheel angular velocities, and riding speed.
- Bicycle lean angle, body center of gravity, primary support points.
- Collision proxy regions and constraint state.
- Real-time FPS, simulation computation time, and constraint-solving time.

All values must come from the running simulation, not fabricated or decorative numbers.

Support pause, resume, single-frame stepping, 0.1× slow motion, 0.5× speed, normal speed, arbitrary crank-angle inspection, camera/view changes, debug-layer toggles, and reset.

While paused, users must be able to adjust crank angle directly and observe the corresponding mechanical and arm poses. Hide debugging information in normal artistic mode.

---

## 09 | Automated verification and mathematical consistency

Build real automated verification rather than relying only on visual impressions.

Verify at least:

### Mechanical consistency

- Left/right crank phase difference, chainring/rear sprocket transmission ratio, chain continuity, cadence-to-wheel-speed relation.
- Error between tire rolling speed and road displacement.
- Relationship between independent pedal flipping and arm grip orientation.

### Biological motion consistency

- Correct count and identity of eight arms throughout the simulation; continuous root attachments.
- Reasonable length variation; arm-tip-to-grip-target error; continuous arm poses.
- Key collision constraints; reasonable sucker orientation; no obvious jump at cycle boundaries.

### Dynamic behavior consistency

- Starting and low speed; stability under different cadences; acceleration/deceleration; coasting; braking; turning; road disturbance.
- Stability during simultaneous operations, low frame rate, and resumption.

Define explicit numerical tolerances for key constraints. Densely sample a full 360° crank cycle rather than a few easy poses. Correct discovered issues and rerun validation. Compute debug data from actual state. Do not use fixed values to manufacture passing tests.

---

## 10 | Autonomous execution, rendering inspection, and iteration

Do not finish immediately after writing the first code version. If your environment offers a terminal, browser, screenshots, file operations, or automated testing, actually use them.

Workflow:

1. Analyze the task and core difficulties.
2. Build mathematical models of mechanics and kinematics.
3. Design program architecture.
4. Complete an initial implementation.
5. Actually run the HTML.
6. Check browser errors.
7. Actually inspect rendered output.
8. Check multiple crank angles and riding states.
9. Execute automated constraint tests.
10. Identify mechanical, biological, animation, and aesthetic defects.
11. Correct them.
12. Rerender and revalidate.
13. Further polish visuals and interaction.

Perform at least two substantive rounds of render inspection and correction. New screenshots, comments, or unrelated edits alone do not count. Prioritize kinematics and drivetrain before visual polish.

Do not fabricate runs, screenshots, test results, or performance data. If limitations prevent a validation, explain it explicitly in final source comments. Do not claim all validation passed without explanation when tools were unavailable.

---

## 11 | Performance and code engineering

Balance computation and rendering cost against visual quality. Consider SVG DOM size, per-frame path updates, filter cost, kinematic solve counts, collision complexity, geometry caching/reuse, dynamic depth sorting, memory stability, long-running performance, and screen-size adaptation.

Aim for smooth real-time animation, targeting 60 FPS on reasonable hardware. Do not secretly remove necessary constraints, reduce arm count, or disable the drivetrain to increase FPS.

Use a clear modular architecture that decouples mechanics, kinematics, dynamics, SVG rendering, interaction, and validation while sharing a unified simulation state.

---

## 12 | Hard rejection conditions

Any of the following constitutes failure:

- Any non-SVG visual rendering.
- The octopus does not have exactly eight independent arms.
- Arms merely sway decoratively.
- Pedaling arms and pedals lack actual kinematic coupling.
- Incorrect left/right crank relationship.
- Pedals cannot independently rotate and flip.
- No reasonable mechanical transmission between chain and wheels.
- Arms visibly penetrate mechanical structures.
- Occlusion, blur, or composition conceals core errors.
- Prerecorded animation evades real-time solving.
- Fabricated debug information or validation results.
- Reducing requirements or complexity to avoid difficulties.
- Lavish backgrounds or particles conceal poor subject quality.
- The final file cannot run entirely offline.
- The work is only an engineering demo without sufficient artistic finish.

---

## 13 | Final deliverable

**octopus_on_wheels.html**

One complete, standalone, fully offline HTML file.

At the beginning of the source, document in comments:

- Core design concept and eight-arm role allocation.
- Kinematic model and drivetrain formulas.
- Pedal flip and arm-grip implementation.
- Collision and spatial occlusion handling.
- Validation actually performed; measured errors and performance.
- Known limitations; major issues discovered and corrected during iteration.

Do not ask me for preferences on style, implementation, algorithms, or interaction. Make all those decisions yourself.

Fully use available reasoning and execution resources. Proactively discover problems, solve them independently, and polish the final work to the highest level you can achieve.

Do not show me a plausible plan. Do not explain how it could be done in theory.

**I want to see it actually work.**

**SVG ONLY.**

**Eight arms. One bicycle. No shortcuts.**

**Surprise me.**
