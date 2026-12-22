function routeOldLink() {
  const hash = location.hash.replace(/^#\/?/, '')
  const links = {
    projects: '/projects/',
    postresume: '/resume.html',
    'post/post1.md': '/writing/first-post/',
    'post/post2.md': '/writing/fourier/',
    'post/post3.md': '/writing/blending-spheres/',
    'post/post4.md': '/writing/polynomial/',
    'post/post5.md': '/writing/word-graphs/',
    'post/post6.md': '/writing/fractals/',
    'post/post7.md': '/writing/verlet/',
    'post/post8.md': '/writing/sphere-packing/',
    'post/post9.md': '/media/post9/index.html',
    'post/post10.md': '/media/post10/index.html',
    'post/post11.md': '/archive/power-meter/',
    'post/post12.md': '/writing/zwift/',
    'post/post13.md': '/writing/'
  }
  if (Object.hasOwn(links, hash)) location.replace(links[hash])
}
routeOldLink()
window.addEventListener('hashchange', routeOldLink)

window.addEventListener('keydown', event => {
  if (event.metaKey || event.ctrlKey || event.altKey || event.repeat) return
  const key = event.key.toLowerCase()
  const egg = document.querySelector('.egg')
  if (egg && (key === 'p' || key === 'escape')) return egg.remove()
  if (key !== 'p') return
  const scene = document.createElement('iframe')
  scene.className = 'egg'
  scene.tabIndex = -1
  scene.title = 'The original spinning knot. Press P to hide it.'
  scene.srcdoc = '<style>body{margin:0}canvas{display:block}</style><div id="scene-container"></div><script type="module" src="/3.js"><\/script>'
  document.body.append(scene)
})
