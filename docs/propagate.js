// Counterfactual propagation for the viewer's "What if" mode: the graph rules of tools/propagate.py
// (its docstring states them and their limits). A simulation, not the text: it adds nothing to the map
// and reads only the links the map cites. tools/test_propagate.py runs this file under node to check
// the two agree.
(function (root) {
  const DROPPED = ["rejected", "reversed", "hava_amina", "deflected"];  // find_tensions.DROPPED; a test checks they match
  const DISPLACES = new Set(["defeats_inference", "reverses_attribution"]);
  const DERIVATION = "derivation";
  const has = (o, k) => Object.hasOwn(o, k);
  const live = row => !DROPPED.includes(row.status || "maskana");
  const liveLinks = (m, types) => m.links.filter(l => types.includes(l.type) && live(l));
  const unique = ids => [...new Set(ids)];

  function checkScenario(pos, assume, drop) {
    const unknown = [...assume, ...drop].filter(i => !has(pos, i));
    if (unknown.length) throw new Error(`not a position in this map: ${unknown.join(", ")}`);
    const both = assume.filter(i => drop.includes(i)).sort();
    if (both.length) throw new Error(`both assumed and dropped: ${both.join(", ")}`);
  }

  // [row id, rule, link id]: the live rows p's own displacing links point at, whatever those links' status.
  const displacedBy = (m, pos, p) => m.links
    .filter(l => DISPLACES.has(l.type) && l.from === p.id && has(pos, l.to) && live(pos[l.to]))
    .map(l => [l.to, l.type, l.id]);

  function supersede(m, pos, assume) {
    const out = {};
    assume.forEach(a => displacedBy(m, pos, pos[a]).forEach(([id, rule, link]) => {
      if (!has(out, id)) out[id] = { id, by: a, rule, link };
    }));
    const clash = assume.filter(i => has(out, i));
    if (clash.length) throw new Error(`the assumptions push each other aside: ${clash.join(", ")}`);
    return out;
  }

  // Whether a link passes a premise's fall on: every depends_on, and a follows_from that is a derivation.
  const carries = l => l.type === "depends_on" || (l.basis ?? DERIVATION) === DERIVATION;
  const leaning = (m, pos, types) => liveLinks(m, types).filter(l => has(pos, l.from) && has(pos, l.to) && carries(l));

  // The record for l's from row, one link further from the root than `before` (null: l's premise is a root).
  const hop = (l, before) => ({ id: l.from, premise: l.to, root: before ? before.root : l.to,
    via_chain: [l.id, ...(before ? before.via_chain : [])] });

  // How many links a seed already lies from its root: 0 for a root.
  const depth = record => record ? record.via_chain.length : 0;
  const seedsAt = (seeds, d) => Object.keys(seeds).filter(i => depth(seeds[i]) === d);

  // {row id: record} for live rows outside `skip` that lean on a seed, found in rounds so each chain is shortest.
  // A seed joins the round of its own depth, so a chain through a seed already far from its root does not win.
  function spread(pos, leans, seeds, skip) {
    const known = { ...seeds }, out = {};
    const last = Math.max(0, ...Object.values(seeds).map(depth));
    let d = 0, frontier = new Set(seedsAt(seeds, 0));
    while (frontier.size || d < last) {
      const found = {};
      leans.forEach(l => {
        const a = l.from;
        const open = !skip.has(a) && !has(known, a) && !has(found, a) && live(pos[a]);
        if (frontier.has(l.to) && open) found[a] = hop(l, known[l.to]);
      });
      Object.assign(known, found);
      Object.assign(out, found);
      d += 1;
      frontier = new Set([...Object.keys(found), ...seedsAt(seeds, d)]);
    }
    return out;
  }

  const rootSeeds = ids => Object.fromEntries([...ids].map(i => [i, null]));

  // The live rows, other than the fallen ones, that `code` still rules like.
  const standing = (rules, pos, fallen, code) => rules
    .filter(l => l.from === code && !fallen.has(l.to) && live(pos[l.to])).map(l => l.to);

  // [{id, target_id, link_id, still_backed_by}] for live codes whose rules_like target fell.
  function unmoor(m, pos, fallen) {
    const rules = liveLinks(m, ["rules_like"]).filter(l => !l.stance_note && has(pos, l.from) && has(pos, l.to));
    return rules.filter(l => fallen.has(l.to) && !fallen.has(l.from) && live(pos[l.from]))
      .map(l => ({ id: l.from, target_id: l.to, link_id: l.id, still_backed_by: standing(rules, pos, fallen, l.from) }));
  }

  // [{id, link_id, to}]: the external propositions an assumed row commits to, which the simulation cannot follow.
  const externalPremises = (m, pos, assume) => m.links
    .filter(l => l.type === "depends_on" && assume.includes(l.from) && !has(pos, l.to))
    .map(l => ({ id: l.from, link_id: l.id, to: l.to }));

  function propagate(m, assume = [], drop = []) {
    const pos = Object.fromEntries(m.positions.map(p => [p.id, p]));
    assume = unique(assume);
    drop = unique(drop);
    checkScenario(pos, assume, drop);
    // A dropped row is reported once, as dropped.
    const superseded = Object.fromEntries(Object.entries(supersede(m, pos, assume)).filter(([i]) => !drop.includes(i)));
    const roots = new Set([...Object.keys(superseded), ...drop]);
    const collapsed = spread(pos, leaning(m, pos, ["depends_on"]), rootSeeds(roots), new Set([...roots, ...assume]));
    const fallen = new Set([...roots, ...Object.keys(collapsed)]);
    const unsupported = spread(pos, leaning(m, pos, ["depends_on", "follows_from"]),
      { ...rootSeeds(roots), ...collapsed }, new Set([...fallen, ...assume]));
    return { superseded, dropped: drop, collapsed, unsupported, unmoored: unmoor(m, pos, fallen),
      external: externalPremises(m, pos, assume), fallen: [...fallen].sort() };
  }

  propagate.DROPPED = DROPPED;
  root.propagate = propagate;
})(typeof module !== "undefined" ? module.exports : globalThis);
