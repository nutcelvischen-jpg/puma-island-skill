import * as THREE from 'three';
import { FLOWS, ISLANDS } from './data.js';
import { createCartoonCharacter } from './characters.js';

function findShortestPath(adjacency, startId, endId) {
  const queue = [[startId]];
  const visited = new Set([startId]);
  while (queue.length > 0) {
    const path = queue.shift();
    const last = path[path.length - 1];
    if (last === endId) return path;
    for (const next of adjacency.get(last) || []) {
      if (!visited.has(next)) {
        visited.add(next);
        queue.push([...path, next]);
      }
    }
  }
  return [startId, endId];
}

const SHOPPER_STYLES = {
  F1: { hatType: 'beret', shirtColor: '#db6a41', hatColor: '#fcea8b', pantsColor: '#3a4659', hairColor: '#3f2e26' },
  F2: { hatType: 'sailor', shirtColor: '#3a9ea5', hatColor: '#48b2b8', pantsColor: '#2f4554', hairColor: '#473329' },
  F3: { hatType: 'cap', shirtColor: '#e07a38', hatColor: '#2b3d54', pantsColor: '#3f4959', hairColor: '#2d2320' },
  F4: { hatType: 'sunhat', shirtColor: '#d99a2b', hatColor: '#f3d89b', pantsColor: '#4a4340', hairColor: '#422f27' },
  F5: { hatType: 'sprout', shirtColor: '#569a5c', hatColor: '#83c26d', pantsColor: '#5c4d3c', hairColor: '#4a352c' },
  F6: { hatType: 'baseball', shirtColor: '#9b6bc9', hatColor: '#fcea8b', pantsColor: '#373b4a', hairColor: '#322520' },
  F7: { hatType: 'glasses', shirtColor: '#c95c65', hatColor: '#f5ede2', pantsColor: '#3c3947', hairColor: '#362721' },
  F8: { hatType: 'cap', shirtColor: '#d9693f', hatColor: '#4888b8', pantsColor: '#394657', hairColor: '#2e2420' },
  F9: { hatType: 'sunhat', shirtColor: '#eb8349', hatColor: '#f5e1b8', pantsColor: '#4e423b', hairColor: '#51372c' },
  F10: { hatType: 'glasses', shirtColor: '#3f84bd', hatColor: '#d8e9f5', pantsColor: '#394252', hairColor: '#2f2420' },
  F11: { hatType: 'sailor', shirtColor: '#2996b8', hatColor: '#2996b8', pantsColor: '#2f4554', hairColor: '#423027' },
  F12: { hatType: 'cap', shirtColor: '#e2683b', hatColor: '#fcea8b', pantsColor: '#3a4659', hairColor: '#2d2320' },
  F13: { hatType: 'beret', shirtColor: '#d95b5b', hatColor: '#f5ede2', pantsColor: '#3c3947', hairColor: '#362721' },
  F14: { hatType: 'sprout', shirtColor: '#4c945c', hatColor: '#83c26d', pantsColor: '#5c4d3c', hairColor: '#4a352c' },
  F15: { hatType: 'sunhat', shirtColor: '#c8603a', hatColor: '#f3d89b', pantsColor: '#4a4340', hairColor: '#51372c' },
  F16: { hatType: 'cap', shirtColor: '#cf7438', hatColor: '#db6a41', pantsColor: '#394657', hairColor: '#2e2420' },
  F17: { hatType: 'baseball', shirtColor: '#d44c54', hatColor: '#fcea8b', pantsColor: '#373b4a', hairColor: '#322520' },
  F18: { hatType: 'beret', shirtColor: '#db6a41', hatColor: '#fff5e4', pantsColor: '#3a4659', hairColor: '#3f2e26' },
  F19: { hatType: 'sailor', shirtColor: '#4888b8', hatColor: '#fcea8b', pantsColor: '#2f4554', hairColor: '#473329' },
  F20: { hatType: 'glasses', shirtColor: '#b94e48', hatColor: '#f5ede2', pantsColor: '#373b4a', hairColor: '#362721' },
  F21: { hatType: 'cap', shirtColor: '#d96e47', hatColor: '#2b3d54', pantsColor: '#3c3947', hairColor: '#2d2320' },
  F22: { hatType: 'sprout', shirtColor: '#4c945c', hatColor: '#83c26d', pantsColor: '#5c4d3c', hairColor: '#4a352c' },
  F23: { hatType: 'glasses', shirtColor: '#3f84bd', hatColor: '#d8e9f5', pantsColor: '#394252', hairColor: '#2f2420' },
  F24: { hatType: 'sunhat', shirtColor: '#d99a2b', hatColor: '#f3d89b', pantsColor: '#4a4340', hairColor: '#51372c' }
};

// Positioned clearly on open plazas/promenades away from buildings, trees, and ponds
const IDLE_SHOPPERS = [
  { islandId: 'skm', offset: [0.46, 0.325, 0.92], rotY: 0.25, hatType: 'beret', shirtColor: '#db6a41', hatColor: '#fcea8b' },
  { islandId: 'topcity', offset: [0.18, 0.30, 0.94], rotY: -0.2, hatType: 'sunhat', shirtColor: '#4888b8', hatColor: '#f3d89b' },
  { islandId: 'mitsui_port', offset: [-0.32, 0.30, 0.94], rotY: 0.3, hatType: 'sailor', shirtColor: '#3a9ea5', hatColor: '#3a9ea5' },
  { islandId: 'tiger_city', offset: [-0.20, 0.325, 0.92], rotY: -0.25, hatType: 'cap', shirtColor: '#e07a38', hatColor: '#2b3d54' },
  { islandId: 'sogo', offset: [0.50, 0.30, 0.92], rotY: 0.2, hatType: 'sunhat', shirtColor: '#d99a2b', hatColor: '#f5e1b8' },
  { islandId: 'parklane', offset: [0.02, 0.30, 0.96], rotY: 0.1, hatType: 'sprout', shirtColor: '#569a5c', hatColor: '#90cf76' },
  { islandId: 'chungyo', offset: [0.0, 0.30, 0.94], rotY: -0.15, hatType: 'glasses', shirtColor: '#c95c65', hatColor: '#f5ede2' },
  { islandId: 'hanshin', offset: [-0.38, 0.30, 0.92], rotY: 0.35, hatType: 'baseball', shirtColor: '#9b6bc9', hatColor: '#fcea8b' },
  { islandId: 'lalaport', offset: [-0.08, 0.30, 1.22], rotY: -0.15, hatType: 'beret', shirtColor: '#d9693f', hatColor: '#fcea8b' },
  { islandId: 'showtime', offset: [0.42, 0.30, 0.94], rotY: 0.2, hatType: 'cap', shirtColor: '#3f84bd', hatColor: '#db6a41' },
  { islandId: 'ocean_museum', offset: [0.52, 0.30, 0.96], rotY: -0.2, hatType: 'sailor', shirtColor: '#2996b8', hatColor: '#2996b8' },
  { islandId: 'fengjia', offset: [0.0, 0.30, 0.96], rotY: 0.15, hatType: 'cap', shirtColor: '#e2683b', hatColor: '#fcea8b' },
  { islandId: 'yizhong', offset: [0.02, 0.30, 0.96], rotY: -0.15, hatType: 'beret', shirtColor: '#d95b5b', hatColor: '#fcea8b' },
  { islandId: 'taichung_park', offset: [0.38, 0.30, 1.32], rotY: 0.25, hatType: 'sprout', shirtColor: '#4c945c', hatColor: '#90cf76' },
  { islandId: 'zhonghua', offset: [0.0, 0.30, 0.96], rotY: -0.1, hatType: 'sunhat', shirtColor: '#c8603a', hatColor: '#f3d89b' },
  { islandId: 'zhongxiao', offset: [0.0, 0.30, 1.04], rotY: 0.2, hatType: 'glasses', shirtColor: '#cf7438', hatColor: '#f5ede2' },
  { islandId: 'daqing', offset: [0.0, 0.30, 1.24], rotY: -0.15, hatType: 'baseball', shirtColor: '#d44c54', hatColor: '#fcea8b' },
  { islandId: 'pu', offset: [0.12, 0.30, 0.92], rotY: 0.2, hatType: 'beret', shirtColor: '#4888b8', hatColor: '#fcea8b' },
  { islandId: 'hku', offset: [0.0, 0.30, 0.94], rotY: -0.2, hatType: 'sunhat', shirtColor: '#d45a6a', hatColor: '#f3d89b' },
  { islandId: 'thu', offset: [0.08, 0.30, 0.96], rotY: 0.15, hatType: 'sprout', shirtColor: '#db6a41', hatColor: '#83c26d' },
  { islandId: 'fcu', offset: [0.42, 0.30, 0.94], rotY: -0.15, hatType: 'glasses', shirtColor: '#b94e48', hatColor: '#f5ede2' },
  { islandId: 'cmu', offset: [-0.12, 0.30, 0.94], rotY: 0.2, hatType: 'glasses', shirtColor: '#3a9ea5', hatColor: '#d8e9f5' },
  { islandId: 'ntcust', offset: [0.0, 0.30, 0.94], rotY: -0.1, hatType: 'cap', shirtColor: '#d96e47', hatColor: '#fcea8b' },
  { islandId: 'ntus', offset: [0.0, 0.30, 1.30], rotY: 0.25, hatType: 'baseball', shirtColor: '#d45a46', hatColor: '#fcea8b' },
  { islandId: 'ncut', offset: [0.0, 0.30, 0.94], rotY: -0.2, hatType: 'cap', shirtColor: '#4e8c6f', hatColor: '#2b3d54' },
  { islandId: 'ltu', offset: [0.44, 0.30, 0.94], rotY: 0.15, hatType: 'beret', shirtColor: '#e07a38', hatColor: '#fcea8b' },
  { islandId: 'ntcu', offset: [0.0, 0.30, 0.94], rotY: -0.15, hatType: 'glasses', shirtColor: '#c45642', hatColor: '#f5ede2' },
  { islandId: 'csmu', offset: [0.0, 0.30, 0.94], rotY: 0.2, hatType: 'glasses', shirtColor: '#3f84bd', hatColor: '#d8e9f5' },
  { islandId: 'nchu', offset: [-0.44, 0.30, 0.94], rotY: -0.2, hatType: 'sprout', shirtColor: '#4c945c', hatColor: '#83c26d' },
  { islandId: 'cyut', offset: [0.0, 0.30, 0.94], rotY: 0.15, hatType: 'cap', shirtColor: '#c95c48', hatColor: '#fcea8b' },
  { islandId: 'au', offset: [-0.36, 0.30, 0.94], rotY: -0.15, hatType: 'sunhat', shirtColor: '#d99a2b', hatColor: '#f5e1b8' }
];

function buildPromenadeWalkCurve(pathIds, islandCenters) {
  const pts = [];
  for (let i = 0; i < pathIds.length - 1; i++) {
    const posA = islandCenters.get(pathIds[i]);
    const posB = islandCenters.get(pathIds[i + 1]);
    const dir = posB.clone().sub(posA).normalize();
    const mid = posA.clone().add(posB).multiplyScalar(0.5);

    if (i === 0) {
      // Start near promenade edge facing the first bridge (avoids center buildings)
      const startPt = posA.clone().addScaledVector(dir, 1.18);
      startPt.y = 0.30;
      pts.push(startPt);
    } else {
      // Detour smoothly along intermediate island's promenade rim instead of cutting through center building
      const prevA = islandCenters.get(pathIds[i - 1]);
      const inDir = posA.clone().sub(prevA).normalize();
      let detourDir = dir.clone().sub(inDir);
      if (detourDir.lengthSq() < 0.08) {
        detourDir.set(-dir.z, 0, dir.x);
      } else {
        detourDir.normalize();
      }
      const detourPt = posA.clone().addScaledVector(detourDir, 1.48);
      detourPt.y = 0.30;
      pts.push(detourPt);
    }

    const entryPt = posA.clone().addScaledVector(dir, 1.62);
    entryPt.y = 0.285;
    const bridgePt = mid.clone();
    bridgePt.y = 0.255;
    const exitPt = posB.clone().addScaledVector(dir, -1.62);
    exitPt.y = 0.285;
    pts.push(entryPt, bridgePt, exitPt);

    if (i === pathIds.length - 2) {
      const endPt = posB.clone().addScaledVector(dir, -1.18);
      endPt.y = 0.30;
      pts.push(endPt);
    }
  }
  return new THREE.CatmullRomCurve3(pts);
}

export function createSimulation(scene, world, onLog) {
  const islandMap = new Map(ISLANDS.map((i) => [i.id, i]));
  const flowGroup = new THREE.Group();
  const courierGroup = new THREE.Group();
  scene.add(flowGroup, courierGroup);

  const flowEntries = [];
  const couriers = [];
  const idleCitizens = [];
  let activeFlowId = null;

  const _pos = new THREE.Vector3();
  const _tan = new THREE.Vector3();

  FLOWS.forEach((flow, idx) => {
    const pathIds = findShortestPath(world.adjacency, flow.from, flow.to);
    const waypoints = pathIds.map((id) => {
      const c = world.islandCenters.get(id).clone();
      c.y = 0.30;
      return c;
    });

    const arcPoints = [];
    for (let i = 0; i < waypoints.length; i++) {
      const pt = waypoints[i].clone();
      pt.y += i > 0 && i < waypoints.length - 1 ? 1.05 : 0.42;
      arcPoints.push(pt);
    }
    if (arcPoints.length === 2) {
      const mid = arcPoints[0].clone().add(arcPoints[1]).multiplyScalar(0.5);
      mid.y += 0.95 + (idx % 3) * 0.18;
      arcPoints.splice(1, 0, mid);
    }

    const arcCurve = new THREE.CatmullRomCurve3(arcPoints);
    const tubeGeo = new THREE.TubeGeometry(arcCurve, 36, 0.042, 8, false);
    const tubeMat = new THREE.MeshStandardMaterial({
      color: flow.color,
      emissive: new THREE.Color(flow.color),
      emissiveIntensity: 0.25,
      transparent: true,
      opacity: 0.78,
      roughness: 0.4
    });
    const tubeMesh = new THREE.Mesh(tubeGeo, tubeMat);
    flowGroup.add(tubeMesh);

    const walkCurve = buildPromenadeWalkCurve(pathIds, world.islandCenters);
    flowEntries.push({ flow, tubeMesh, tubeMat, walkCurve, arcCurve });

    spawnShopper(flow, walkCurve, idx * 0.11);
  });

  IDLE_SHOPPERS.forEach((cfg, idx) => {
    const center = world.islandCenters.get(cfg.islandId);
    if (!center) return;
    const char = createCartoonCharacter({
      hatType: cfg.hatType,
      shirtColor: cfg.shirtColor,
      hatColor: cfg.hatColor,
      scale: 0.95
    });
    char.group.position.set(
      center.x + cfg.offset[0],
      cfg.offset[1],
      center.z + cfg.offset[2]
    );
    char.group.rotation.y = cfg.rotY;
    courierGroup.add(char.group);
    idleCitizens.push({ char, phase: idx * 0.37 });
  });

  function spawnShopper(flow, walkCurve, initialProgress = 0) {
    const style = SHOPPER_STYLES[flow.id] || {};
    const char = createCartoonCharacter({
      ...style,
      cargoColor: flow.color,
      scale: 1.05
    });
    courierGroup.add(char.group);

    couriers.push({
      flow,
      walkCurve,
      char,
      baseScale: 1.05,
      progress: initialProgress % 1,
      phase: initialProgress,
      speed: 0.11 + Math.random() * 0.04
    });
  }

  function emitDispatchLog(flow) {
    if (!onLog) return;
    const now = new Date();
    const hh = String(now.getHours()).padStart(2, '0');
    const mm = String(now.getMinutes()).padStart(2, '0');
    const ss = String(now.getSeconds()).padStart(2, '0');
    onLog({
      time: `${hh}:${mm}:${ss}`,
      flowId: flow.id,
      role: flow.role,
      resource: flow.resource,
      fromName: islandMap.get(flow.from)?.name || flow.from,
      toName: islandMap.get(flow.to)?.name || flow.to
    });
  }

  function highlightFlow(flowId) {
    activeFlowId = flowId;
    for (const entry of flowEntries) {
      const isSelected = flowId === null || entry.flow.id === flowId;
      entry.tubeMat.opacity = isSelected ? 0.94 : 0.16;
      entry.tubeMat.emissiveIntensity = entry.flow.id === flowId ? 0.85 : 0.22;
    }
  }

  function setShowFlows(visible) {
    flowGroup.visible = visible;
  }

  function setShowCouriers(visible) {
    courierGroup.visible = visible;
  }

  emitDispatchLog(FLOWS[0]);
  emitDispatchLog(FLOWS[1]);

  function update(dt, elapsed) {
    for (const c of couriers) {
      c.progress += dt * c.speed;
      if (c.progress >= 1) {
        c.progress -= 1;
        emitDispatchLog(c.flow);
      }

      c.walkCurve.getPointAt(c.progress, _pos);
      c.walkCurve.getTangentAt(c.progress, _tan);

      c.char.group.position.copy(_pos);
      c.char.group.rotation.y = Math.atan2(_tan.x, _tan.z);

      // Soft scale fade-in/out at route ends so shoppers never abruptly teleport
      const fade = c.progress < 0.06 ? c.progress / 0.06 : c.progress > 0.94 ? (1 - c.progress) / 0.06 : 1;
      c.char.group.scale.setScalar(Math.max(0.01, fade) * c.baseScale);
      c.char.animate(elapsed, c.phase, true);
    }

    for (const citizen of idleCitizens) {
      citizen.char.animate(elapsed, citizen.phase, false);
    }

    if (activeFlowId) {
      for (const entry of flowEntries) {
        if (entry.flow.id === activeFlowId) {
          entry.tubeMat.emissiveIntensity = 0.72 + Math.sin(elapsed * 4) * 0.22;
        }
      }
    }
  }

  return {
    setShowFlows,
    setShowCouriers,
    highlightFlow,
    update
  };
}
