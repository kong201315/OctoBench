# Draft evaluation protocol

1. Freeze the original prompt. Record model/version, agent harness, tools, reasoning setting, date, budget, retries and runtime; mark unknowns explicitly.
2. Preserve original bytes and SHA-256. Separate author claims and evaluator measurements.
3. Review source and run in isolated Chromium with networking blocked. Capture desktop 1440×900 and mobile 390×844 screenshots, plus alternate views.
4. Exercise actual controls for speed, steering, braking, pause, step, camera, and debug. Prefer anonymized visual review.
5. Future independent adapters must measure actual final geometry, both pedal contacts, crank phase, chain continuity, 360° sampling including the 0°/360° seam, wheel travel, freewheel, and collisions under combined stress. Do not compare a computed value to its own definition and call it independent physics evidence.
6. Separate smoke checks, model self-tests, independent measurements, and subjective scores. Repeat trials and record resource usage in original units, not invented cross-provider conversions.

Only the basic smoke checks are implemented here; full geometry adapters and a formal benchmark rerun remain pending.
