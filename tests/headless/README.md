# Headless smoke test

Runs the app in jsdom with a stand-in for the platform (no real data).

    cd tests/headless && npm init -y && npm install jsdom@24
    node smoke.js ../../app/index.html visitor
    node smoke.js ../../app/index.html member
    node smoke.js ../../app/index.html owner

Each run prints the rendered results, map pins, footer, visible tabs and any script errors.
Expected: errors = [] for all three roles, mapPins > 0, footer shows the settings phone for member and owner.
It does not replace the manual smoke test on the live link.
