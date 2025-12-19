// Scene
const scene = new THREE.Scene();

// Camera
const camera = new THREE.PerspectiveCamera(
  60,
  window.innerWidth / window.innerHeight,
  0.1,
  1000
);
camera.position.z = 8;

// Renderer
const renderer = new THREE.WebGLRenderer({ antialias: true });
renderer.setSize(window.innerWidth, window.innerHeight);
renderer.setPixelRatio(window.devicePixelRatio);
document.body.appendChild(renderer.domElement);

// Group
const group = new THREE.Group();
scene.add(group);

// Load images
const loader = new THREE.TextureLoader();
const images = [
  "img1.jpg","img2.jpg","img3.jpg","img4.jpg","img5.jpg",
  "img6.jpg","img7.jpg","img8.jpg","img9.jpg","img10.jpg","img11.jpg"
];

const planes = [];
const velocity = [];

// Create photo planes
images.forEach((img, i) => {
  const texture = loader.load(`images/${img}`);
  const material = new THREE.MeshBasicMaterial({
    map: texture,
    transparent: true
  });

  const geometry = new THREE.PlaneGeometry(1.5, 1);
  const mesh = new THREE.Mesh(geometry, material);

  const angle = (i / images.length) * Math.PI * 2;
  mesh.position.set(
    Math.cos(angle) * 3,
    Math.sin(angle) * 3,
    (Math.random() - 0.5) * 2
  );

  group.add(mesh);
  planes.push(mesh);
  velocity.push(new THREE.Vector3());
});

// Mouse interaction
let mouseX = 0;
let mouseY = 0;

document.addEventListener("mousemove", e => {
  mouseX = (e.clientX / window.innerWidth - 0.5) * 2;
  mouseY = (e.clientY / window.innerHeight - 0.5) * 2;
});

document.addEventListener("wheel", e => {
  camera.position.z += e.deltaY * 0.002;
  camera.position.z = THREE.MathUtils.clamp(camera.position.z, 4, 14);
});

// Physics animation
function animate() {
  requestAnimationFrame(animate);

  // Rotate group
  group.rotation.y += mouseX * 0.02;
  group.rotation.x += mouseY * 0.02;

  // Floating physics
  planes.forEach((p, i) => {
    velocity[i].x += (Math.random() - 0.5) * 0.002;
    velocity[i].y += (Math.random() - 0.5) * 0.002;

    velocity[i].multiplyScalar(0.98);
    p.position.add(velocity[i]);
  });

  renderer.render(scene, camera);
}

animate();

// Resize
window.addEventListener("resize", () => {
  camera.aspect = window.innerWidth / window.innerHeight;
  camera.updateProjectionMatrix();
  renderer.setSize(window.innerWidth, window.innerHeight);
});
