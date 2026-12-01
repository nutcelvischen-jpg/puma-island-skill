import * as THREE from 'three';
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';
import { RoundedBoxGeometry } from 'three/addons/geometries/RoundedBoxGeometry.js';
import { mergeGeometries } from 'three/addons/utils/BufferGeometryUtils.js';
import { HEX_R, HEX_SPACING, ISLANDS } from './data.js';

export function axialToWorld(q, r) {
  const x = HEX_SPACING * Math.sqrt(3) * (q + r / 2);
  const z = HEX_SPACING * 1.5 * r;
  return new THREE.Vector3(x, 0, z);
}

export function createWorld(scene, env, renderer, { onLoaded, onError } = {}) {
  const islandMeshes = [];
  const islandCenters = new Map();
  const adjacency = new Map();
  const ferrisWheels = [];
  const ferrisPods = [];
  const viaductCars = [];

  ISLANDS.forEach((isl) => {
    islandCenters.set(isl.id, axialToWorld(isl.q, isl.r));
    adjacency.set(isl.id, []);
  });

  for (let i = 0; i < ISLANDS.length; i++) {
    for (let j = i + 1; j < ISLANDS.length; j++) {
      const a = ISLANDS[i];
      const b = ISLANDS[j];
      const dq = a.q - b.q;
      const dr = a.r - b.r;
      const dist = (Math.abs(dq) + Math.abs(dq + dr) + Math.abs(dr)) / 2;
      if (dist === 1) {
        adjacency.get(a.id).push(b.id);
        adjacency.get(b.id).push(a.id);
      }
    }
  }

  // Load Blender-authored Taichung Malls Diorama GLB
  const loader = new GLTFLoader();
  loader.load(
    './assets/taichung_malls.glb',
    (gltf) => {
      const root = gltf.scene;
      const islandGroups = new Map();

      function resolveIslandId(obj) {
        let curr = obj;
        while (curr) {
          if (curr.name && curr.name.startsWith('Island_')) {
            return curr.name.slice('Island_'.length);
          }
          curr = curr.parent;
        }
        return null;
      }

      function isUnderFerris(obj) {
        let curr = obj;
        while (curr) {
          if (curr.name === 'FerrisWheel') return true;
          curr = curr.parent;
        }
        return false;
      }

      root.traverse((obj) => {
        if (obj.name && obj.name.startsWith('Island_')) {
          islandGroups.set(obj.name.slice('Island_'.length), obj);
        }
        if (obj.name === 'FerrisWheel') {
          ferrisWheels.push(obj);
        } else if (obj.name && obj.name.startsWith('FerrisPod_')) {
          ferrisPods.push(obj);
        }

        if (!obj.isMesh) return;

        const ownerId = resolveIslandId(obj);
        if (ownerId) {
          obj.userData.islandId = ownerId;
          islandMeshes.push(obj);
        }

        const mat = obj.material;
        if (mat) {
          mat.envMapIntensity = 0.42;

          if (mat.name === 'Mat_Glass') {
            mat.transparent = true;
            mat.opacity = 0.72;
            mat.roughness = 0.12;
            mat.metalness = 0.25;
            mat.envMapIntensity = 0.9;
          } else if (mat.name === 'Mat_WinWarm') {
            mat.emissive = new THREE.Color('#ffbe55');
            env.registerEmissive(mat, 1.9);
          } else if (mat.name === 'Mat_WinCool') {
            mat.emissive = new THREE.Color('#58c7ff');
            env.registerEmissive(mat, 1.65);
          } else if (mat.name === 'Mat_LampGlow') {
            mat.emissive = new THREE.Color('#ffd369');
            env.registerEmissive(mat, 2.3);
          }
        }

        // Disable castShadow on moving FerrisWheel meshes so static shadow map has no frozen ghosting
        obj.castShadow = !isUnderFerris(obj);
        obj.receiveShadow = true;
      });

      scene.add(root);
      root.updateMatrixWorld(true);

      const islandHeights = new Map();
      const box = new THREE.Box3();
      for (const [id, grp] of islandGroups.entries()) {
        box.setFromObject(grp);
        islandHeights.set(id, box.max.y);
      }

      if (renderer) {
        renderer.shadowMap.needsUpdate = true;
      }
      if (onLoaded) {
        onLoaded(islandHeights);
      }
    },
    undefined,
    (err) => {
      console.error('Failed to load taichung_malls.glb:', err);
      if (onError) onError(err);
    }
  );

  // Elevated Taiwan Boulevard / 74 Expressway routed cleanly north of all 31 islands (r = -2 edge is z = -9.1)
  const viaductCurve = new THREE.CatmullRomCurve3([
    new THREE.Vector3(-17.0, -0.32, -8.8),
    new THREE.Vector3(-14.2, 1.95, -10.1),
    new THREE.Vector3(-7.0, 2.35, -10.35),
    new THREE.Vector3(0.0, 2.35, -10.40),
    new THREE.Vector3(7.0, 2.35, -10.35),
    new THREE.Vector3(14.2, 1.95, -10.1),
    new THREE.Vector3(17.0, -0.32, -8.8)
  ]);

  const viaductSamples = 84;
  const roadMat = new THREE.MeshStandardMaterial({ color: '#494d54', roughness: 0.82 });
  const guardMat = new THREE.MeshStandardMaterial({ color: '#e6dfd5', roughness: 0.7 });
  const dashMat = new THREE.MeshBasicMaterial({ color: '#fcea8b' });
  const pierMat = new THREE.MeshStandardMaterial({ color: '#cfc4b6', roughness: 0.85 });

  const deckGeos = [];
  const curbGeos = [];
  const dashGeos = [];
  const pierGeos = [];

  const pts = viaductCurve.getPoints(viaductSamples);
  const segMatrix = new THREE.Matrix4();
  const segQuat = new THREE.Quaternion();
  const upVec = new THREE.Vector3(0, 1, 0);
  const segDir = new THREE.Vector3();

  for (let i = 0; i < pts.length - 1; i++) {
    const p0 = pts[i];
    const p1 = pts[i + 1];
    const segLen = p0.distanceTo(p1);
    const mid = p0.clone().add(p1).multiplyScalar(0.5);
    segDir.subVectors(p1, p0).normalize();

    const targetPos = p1.clone();
    const mLook = new THREE.Matrix4().lookAt(p0, targetPos, upVec);
    segQuat.setFromRotationMatrix(mLook);

    const deck = new THREE.BoxGeometry(0.92, 0.14, segLen + 0.06);
    segMatrix.compose(mid, segQuat, new THREE.Vector3(1, 1, 1));
    deck.applyMatrix4(segMatrix);
    deckGeos.push(deck);

    for (const side of [-0.44, 0.44]) {
      const curb = new THREE.BoxGeometry(0.08, 0.2, segLen + 0.06);
      const offset = new THREE.Vector3(side, 0.08, 0).applyQuaternion(segQuat);
      segMatrix.compose(mid.clone().add(offset), segQuat, new THREE.Vector3(1, 1, 1));
      curb.applyMatrix4(segMatrix);
      curbGeos.push(curb);
    }

    if (i % 2 === 0) {
      const dash = new THREE.BoxGeometry(0.05, 0.01, segLen * 0.55);
      const offset = new THREE.Vector3(0, 0.075, 0).applyQuaternion(segQuat);
      segMatrix.compose(mid.clone().add(offset), segQuat, new THREE.Vector3(1, 1, 1));
      dash.applyMatrix4(segMatrix);
      dashGeos.push(dash);
    }

    // Place piers only in open water clear of all islands & above water surface
    if (i % 10 === 7 && mid.y > 0.65) {
      let clear = true;
      for (const center of islandCenters.values()) {
        if (Math.hypot(mid.x - center.x, mid.z - center.z) < HEX_R + 0.55) {
          clear = false;
          break;
        }
      }
      if (clear) {
        const pierH = mid.y + 0.26;
        const pier = new THREE.CylinderGeometry(0.14, 0.18, pierH, 8);
        pier.translate(mid.x, mid.y - pierH * 0.5, mid.z);
        pierGeos.push(pier);
      }
    }
  }

  const mergedDeck = new THREE.Mesh(mergeGeometries(deckGeos), roadMat);
  mergedDeck.castShadow = true;
  mergedDeck.receiveShadow = true;
  const mergedCurbs = new THREE.Mesh(mergeGeometries(curbGeos), guardMat);
  mergedCurbs.castShadow = true;
  mergedCurbs.receiveShadow = true;
  const mergedDashes = new THREE.Mesh(mergeGeometries(dashGeos), dashMat);
  scene.add(mergedDeck, mergedCurbs, mergedDashes);

  if (pierGeos.length > 0) {
    const mergedPiers = new THREE.Mesh(mergeGeometries(pierGeos), pierMat);
    mergedPiers.castShadow = true;
    mergedPiers.receiveShadow = true;
    scene.add(mergedPiers);
  }

  deckGeos.forEach((g) => g.dispose());
  curbGeos.forEach((g) => g.dispose());
  dashGeos.forEach((g) => g.dispose());
  pierGeos.forEach((g) => g.dispose());

  // Animated Taiwan Blvd Buses & Cars (shared geometry + castShadow=false to avoid static shadow ghosts)
  const carColors = ['#db6a41', '#fcea8b', '#3a9ea5', '#4888b8', '#ffffff'];
  const busBodyGeo = new RoundedBoxGeometry(0.20, 0.14, 0.48, 1, 0.02);
  const carBodyGeo = new RoundedBoxGeometry(0.20, 0.11, 0.34, 1, 0.02);
  const busCabGeo = new RoundedBoxGeometry(0.16, 0.07, 0.40, 1, 0.02);
  const carCabGeo = new RoundedBoxGeometry(0.16, 0.07, 0.18, 1, 0.02);
  const cabMat = new THREE.MeshStandardMaterial({ color: '#f8f8f6', roughness: 0.3 });

  for (let i = 0; i < 14; i++) {
    const isBus = i % 3 === 0;
    const car = new THREE.Group();
    const body = new THREE.Mesh(
      isBus ? busBodyGeo : carBodyGeo,
      new THREE.MeshStandardMaterial({ color: carColors[i % carColors.length], roughness: 0.45 })
    );
    body.position.y = isBus ? 0.095 : 0.08;
    const cab = new THREE.Mesh(isBus ? busCabGeo : carCabGeo, cabMat);
    cab.position.set(0, isBus ? 0.175 : 0.15, -0.02);
    car.add(body, cab);
    scene.add(car);

    viaductCars.push({
      mesh: car,
      t: (i / 14) % 1,
      dir: i % 2 === 0 ? 1 : -1,
      laneOffset: i % 2 === 0 ? 0.2 : -0.2,
      speed: 0.036 + (i % 3) * 0.006
    });
  }

  // Pre-allocated scratch vectors to eliminate per-frame GC
  const _pos = new THREE.Vector3();
  const _tan = new THREE.Vector3();
  const _right = new THREE.Vector3();
  const _look = new THREE.Vector3();

  function update(dt) {
    for (const wheel of ferrisWheels) {
      wheel.rotation.z += dt * 0.36;
      for (const pod of ferrisPods) {
        pod.rotation.z = -wheel.rotation.z;
      }
    }
    for (const c of viaductCars) {
      c.t = (c.t + dt * c.speed * c.dir + 1) % 1;
      viaductCurve.getPointAt(c.t, _pos);
      viaductCurve.getTangentAt(c.t, _tan);
      _right.set(-_tan.z, 0, _tan.x).normalize();

      c.mesh.position.copy(_pos).addScaledVector(_right, c.laneOffset);
      c.mesh.position.y += 0.075;

      // Pitch & yaw with ramp slope
      _look.copy(_tan);
      if (c.dir < 0) _look.negate();
      c.mesh.lookAt(_pos.x + _right.x * c.laneOffset + _look.x, c.mesh.position.y + _look.y, _pos.z + _right.z * c.laneOffset + _look.z);

      // Smooth fade at endpoints so vehicles enter/exit ramps cleanly
      const edgeScale = c.t < 0.05 ? c.t / 0.05 : c.t > 0.95 ? (1 - c.t) / 0.05 : 1;
      c.mesh.scale.setScalar(Math.max(0.01, edgeScale));
    }
  }

  return {
    islandMeshes,
    islandCenters,
    adjacency,
    update
  };
}
