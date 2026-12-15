/* ============================================================================
   "Primero en la lista" — COM-208, Entrega 05
   Fernanda Diez y Amanda González

   Cuatro partes:
     1. Cifras   — rellena los números del texto leyéndolos de datos/cifras.json
     2. Papeleta — la papeleta interactiva de Antofagasta (capítulo 1)
     3. Gráficos — inserta los cuatro gráficos de Altair con vega-embed
     4. Fichas   — las tarjetas de casos del capítulo 8
     5. Movimiento — la entrada de cada bloque, las cifras que se cuentan solas
                     y el número del capítulo que flota

   Regla que nos pusimos: ninguna cifra del reportaje está escrita a mano en el
   HTML definitivo. Todas salen de datos/cifras.json, que genera el script de
   análisis. Los números escritos en el HTML son el respaldo para cuando no hay
   JavaScript, y la consola avisa si alguno quedó distinto del dato real.
   ========================================================================= */

/* ------------------------------------------------------------------ 1. CIFRAS */
const formatos = {
  entero:   (v) => Number(v).toLocaleString('es-CL'),
  pct0:     (v) => Math.round(Number(v)).toLocaleString('es-CL'),
  pct1:     (v) => Number(v).toLocaleString('es-CL', {minimumFractionDigits:1, maximumFractionDigits:1}),
  dec1:     (v) => Number(v).toLocaleString('es-CL', {minimumFractionDigits:1, maximumFractionDigits:1}),
  dec2:     (v) => Number(v).toLocaleString('es-CL', {minimumFractionDigits:2, maximumFractionDigits:2}),
  millones: (v) => '$' + (Number(v)/1e6).toLocaleString('es-CL', {minimumFractionDigits:1, maximumFractionDigits:1}) + ' millones',
};

async function ponerCifras() {
  let cifras;
  try {
    cifras = await (await fetch('datos/cifras.json')).json();
  } catch (e) {
    console.warn('No se pudo leer datos/cifras.json; quedan los números de respaldo del HTML.', e);
    return null;
  }
  document.querySelectorAll('[data-cifra]').forEach((el) => {
    const clave = el.dataset.cifra;
    if (!(clave in cifras)) { console.warn('Cifra que no existe en el JSON:', clave); return; }
    const fmt = formatos[el.dataset.formato || 'entero'] || formatos.entero;
    const nuevo = fmt(cifras[clave]);
    const viejo = el.textContent.trim();
    if (viejo && viejo !== nuevo) console.info('Cifra actualizada:', clave, viejo, '→', nuevo);
    el.textContent = nuevo;
  });
  return cifras;
}


/* ------------------------------------------------------------------ SONIDO
   Un lápiz marcando la papeleta. No usamos archivos de audio: el sonido se
   sintetiza en el momento con la Web Audio API, así no hay nada que descargar
   y funciona aunque el sitio esté sin conexión.
   Receta del trazo: ruido blanco pasado por un filtro de banda angosta que
   sube de tono, con una envolvente muy corta. Dos trazos seguidos suenan como
   la cruz que uno hace en el voto.
   Parte encendido, se puede apagar en la barra de arriba y la elección queda
   guardada en el navegador.                                                  */
const sonido = (() => {
  let ctx = null, ruido = null, activo = true;
  try { activo = localStorage.getItem('sonido') !== 'off'; } catch (e) { /* sin localStorage, da igual */ }

  const prepara = () => {
    if (ctx) return true;
    const AC = window.AudioContext || window.webkitAudioContext;
    if (!AC) return false;
    ctx = new AC();
    // un segundo de ruido blanco, reutilizado en cada trazo
    ruido = ctx.createBuffer(1, ctx.sampleRate, ctx.sampleRate);
    const d = ruido.getChannelData(0);
    for (let i = 0; i < d.length; i++) d[i] = Math.random() * 2 - 1;
    return true;
  };

  // un trazo: ruido filtrado, 110 ms, con el filtro subiendo de tono
  const trazo = (t0, dur, vol, desde, hasta) => {
    const src = ctx.createBufferSource();
    src.buffer = ruido;
    src.loop = true;
    const banda = ctx.createBiquadFilter();
    banda.type = 'bandpass';
    banda.Q.value = 1.4;
    banda.frequency.setValueAtTime(desde, t0);
    banda.frequency.exponentialRampToValueAtTime(hasta, t0 + dur);
    const alto = ctx.createBiquadFilter();
    alto.type = 'highpass';
    alto.frequency.value = 700;
    const g = ctx.createGain();
    g.gain.setValueAtTime(0, t0);
    g.gain.linearRampToValueAtTime(vol, t0 + 0.012);
    g.gain.exponentialRampToValueAtTime(0.0001, t0 + dur);
    src.connect(banda); banda.connect(alto); alto.connect(g); g.connect(ctx.destination);
    src.start(t0); src.stop(t0 + dur + 0.02);
  };

  return {
    get activo() { return activo; },
    alternar() {
      activo = !activo;
      try { localStorage.setItem('sonido', activo ? 'on' : 'off'); } catch (e) { /* nada */ }
      return activo;
    },
    // la cruz del voto: dos trazos cruzados
    marca() {
      if (!activo || !prepara()) return;
      if (ctx.state === 'suspended') ctx.resume();
      const t = ctx.currentTime;
      trazo(t,         0.11, 0.16, 1500, 3200);
      trazo(t + 0.085, 0.13, 0.13, 2600, 1400);
    },
    // una moneda que cae sobre la mesa, al entrar a los capítulos de la plata.
    // Son cuatro rebotes, cada uno más suave, más agudo y más cerca del
    // anterior (una moneda que rebota acelera), y después el giro: la moneda
    // dando vueltas sobre el canto hasta quedarse quieta. Ese giro es un tono
    // con un temblor que se va acelerando, que es justo lo que hace el sonido
    // real cuando el disco se va acostando.
    moneda() {
      if (!activo || !prepara()) return;
      if (ctx.state === 'suspended') ctx.resume();
      if (ctx.state !== 'running') return;       // sin permiso del navegador, nada
      const t0 = ctx.currentTime;
      const MODOS = [1, 1.593, 2.136, 2.653, 3.27];   // modos de un disco metálico

      // un rebote: el golpe seco contra la mesa más el repique del metal
      const rebote = (t, vol, agudeza) => {
        const src = ctx.createBufferSource();
        src.buffer = ruido; src.loop = true;
        const corte = ctx.createBiquadFilter();
        corte.type = 'highpass'; corte.frequency.value = 5500;
        const gi = ctx.createGain();
        gi.gain.setValueAtTime(vol * 0.55, t);
        gi.gain.exponentialRampToValueAtTime(0.0001, t + 0.008);
        src.connect(corte); corte.connect(gi); gi.connect(ctx.destination);
        src.start(t); src.stop(t + 0.03);

        MODOS.forEach((m, i) => {
          const o = ctx.createOscillator(), g = ctx.createGain();
          o.type = 'sine';
          o.frequency.setValueAtTime(4150 * agudeza * m, t);
          const dur = 0.26 / (1 + i * 0.95);
          g.gain.setValueAtTime(0, t);
          g.gain.linearRampToValueAtTime(vol / (1 + i * 0.8), t + 0.003);
          g.gain.exponentialRampToValueAtTime(0.0001, t + dur);
          o.connect(g); g.connect(ctx.destination);
          o.start(t); o.stop(t + dur + 0.02);
        });
      };

      rebote(t0,         0.090, 1.00);
      rebote(t0 + 0.170, 0.055, 1.03);
      rebote(t0 + 0.280, 0.032, 1.06);
      rebote(t0 + 0.355, 0.018, 1.09);

      // el giro: un tono con temblor, y el temblor se acelera
      const tg = t0 + 0.390, largo = 0.62;
      const giro = ctx.createOscillator();
      giro.type = 'sine'; giro.frequency.setValueAtTime(4300, tg);
      const trem = ctx.createGain();                  // oscila entre 0 y 1
      trem.gain.setValueAtTime(0.5, tg);
      const lfo = ctx.createOscillator(), lfoAmp = ctx.createGain();
      lfo.type = 'sine';
      lfo.frequency.setValueAtTime(14, tg);
      lfo.frequency.linearRampToValueAtTime(48, tg + largo);
      lfoAmp.gain.setValueAtTime(0.5, tg);
      lfo.connect(lfoAmp); lfoAmp.connect(trem.gain);
      const env = ctx.createGain();
      env.gain.setValueAtTime(0.030, tg);
      env.gain.exponentialRampToValueAtTime(0.0001, tg + largo);
      giro.connect(trem); trem.connect(env); env.connect(ctx.destination);
      giro.start(tg); giro.stop(tg + largo + 0.02);
      lfo.start(tg);   lfo.stop(tg + largo + 0.02);
    },
    // el timbre del vocal de mesa cuando se revelan los electos
    timbre() {
      if (!activo || !prepara()) return;
      if (ctx.state === 'suspended') ctx.resume();
      const t = ctx.currentTime;
      trazo(t, 0.05, 0.22, 320, 180);
      const g = ctx.createGain(), o = ctx.createOscillator();
      o.type = 'sine'; o.frequency.setValueAtTime(190, t);
      o.frequency.exponentialRampToValueAtTime(90, t + 0.14);
      g.gain.setValueAtTime(0.16, t);
      g.gain.exponentialRampToValueAtTime(0.0001, t + 0.16);
      o.connect(g); g.connect(ctx.destination);
      o.start(t); o.stop(t + 0.18);
    },
  };
})();

function interruptorSonido() {
  const b = document.getElementById('sonido');
  if (!b) return;
  const pinta = () => {
    const on = sonido.activo;
    // Un parlante dibujado, con ondas cuando está encendido y una equis cuando
    // está apagado. El punto de antes no decía de qué era el botón.
    const ondas = on
      ? '<path class="onda" d="M12.1 5.9a4.5 4.5 0 0 1 0 6.2"/>' +
        '<path class="onda" d="M14.7 3.5a8 8 0 0 1 0 11"/>'
      : '<path class="onda" d="M12.5 6.4 17 11.6M17 6.4l-4.5 5.2"/>';
    b.innerHTML = '<svg class="icono-son" viewBox="0 0 19 18" aria-hidden="true">' +
                  '<path d="M2 6h3.2L9.5 2.5v13L5.2 12H2z"/>' + ondas + '</svg>' +
                  '<span class="solo-ancho">Sonido</span>';
    b.setAttribute('aria-pressed', String(on));
    b.setAttribute('aria-label', on ? 'Sonido del lápiz encendido' : 'Sonido del lápiz apagado');
    b.title = on ? 'Apagar el sonido del lápiz' : 'Encender el sonido del lápiz';
  };
  b.addEventListener('click', () => { sonido.alternar(); pinta(); });
  pinta();
}

/* ------- el reparto de las 702 listas: los anchos salen de las mismas cifras
   que los números de abajo, para que no puedan contar una cosa y mostrar otra */
function repartirListas(cifras) {
  const barra = document.querySelector('.reparto-barra');
  if (!barra || !cifras) return;
  const total = cifras.listas_total;
  if (!total) return;
  barra.querySelectorAll('.reparto-trozo').forEach((t) => {
    const n = cifras[t.dataset.trozo];
    if (typeof n === 'number') t.style.width = (100 * n / total) + '%';
  });
}

/* ------------------------------------------- la lista de dos, para marcarla */
function armarListaDeDos() {
  const caja = document.querySelector('.lista-dos');
  // Cada fila se pinta con la fuerza de su propio porcentaje. Lo leemos del
  // número que ya quedó escrito en la fila, para que no haya dos versiones
  // del dato: si cambia la base, cambia también el color.
  if (caja) {
    caja.querySelectorAll('.lista-dos-fila').forEach((fila) => {
      const dato = fila.querySelector('[data-cifra]');
      const pct = dato ? parseFloat(String(dato.textContent).replace(',', '.')) : NaN;
      if (Number.isFinite(pct)) fila.style.setProperty('--tinte', (pct / 100).toFixed(3));
    });
  }
  if (!caja) return;
  // Mismo gesto que la papeleta de arriba: el navegador lleva el foco a la
  // vista al apretar un botón, y eso daba un salto molesto.
  caja.addEventListener('mousedown', (ev) => {
    if (ev.target.closest('.lista-dos-fila')) ev.preventDefault();
  });
  caja.addEventListener('click', (ev) => {
    const b = ev.target.closest('.lista-dos-fila');
    if (!b) return;
    const marcado = b.getAttribute('aria-pressed') === 'true';
    b.setAttribute('aria-pressed', marcado ? 'false' : 'true');
    if (!marcado) sonido.marca();
  });
}

/* ---------------------------------------------------------------- 2. PAPELETA */
const ORDINAL = {
  H: ['primero','segundo','tercero','cuarto','quinto','sexto','séptimo','octavo','noveno','décimo','undécimo'],
  M: ['primera','segunda','tercera','cuarta','quinta','sexta','séptima','octava','novena','décima','undécima'],
};
const ordinal = (pos, sexo) => (ORDINAL[sexo === 'M' ? 'M' : 'H'][pos - 1] || pos + '°');

async function armarPapeleta() {
  const caja = document.getElementById('papeleta');
  if (!caja) return;
  let datos;
  try {
    datos = await (await fetch('datos/papeleta.json')).json();
  } catch (e) {
    caja.innerHTML = '<p class="papeleta-pie">No se pudo cargar la papeleta.</p>';
    console.warn('No se pudo leer datos/papeleta.json', e);
    return;
  }

  // Dibujamos las 13 listas en el orden real de la papeleta.
  caja.innerHTML = datos.listas.map((L) => `
    <div class="lista">
      <div class="lista-cab">
        <span class="lista-letra">${L.letra}</span>
        <span class="lista-pacto">${L.pacto}</span>
      </div>
      <ul class="lista-nombres">
        ${L.n.map((c) => `
          <li><button class="cand${c.e ? ' electo' : ''}" type="button"
                      data-num="${c.num}" data-nombre="${c.nombre}"
                      data-pos="${c.pos}" data-tam="${c.tam}"
                      data-sexo="${c.s}" data-electo="${c.e}">
            <span class="cand-num">${c.num}</span>
            <span class="cand-nombre">${c.nombre}
              <span class="cand-partido">${c.partido}</span></span>
          </button></li>`).join('')}
      </ul>
    </div>`).join('');

  const revelacion = document.getElementById('revelacion');
  const linea      = document.getElementById('revelacion-linea');
  const boton      = document.getElementById('boton-electos');
  const remate     = document.getElementById('remate');

  // Al apretar un nombre, el navegador le da el foco al botón y arrastra la
  // página hasta él. Le quitamos el foco automático del mousedown y lo ponemos
  // nosotros sin mover el scroll, así la papeleta se queda donde está.
  caja.addEventListener('mousedown', (ev) => {
    if (ev.target.closest('.cand')) ev.preventDefault();
  });

  caja.addEventListener('click', (ev) => {
    const b = ev.target.closest('.cand');
    if (!b) return;
    caja.querySelectorAll('.cand.marcada').forEach((x) => x.classList.remove('marcada'));
    b.classList.add('marcada');
    caja.classList.add('elegida');
    sonido.marca();

    const nombre = b.dataset.nombre;
    const pos    = Number(b.dataset.pos);
    const tam    = Number(b.dataset.tam);
    const electo = b.dataset.electo === '1';
    const ord    = ordinal(pos, b.dataset.sexo);

    linea.innerHTML = `${nombre} iba <b>${ord}</b> de los ${tam} nombres de su lista. ` +
                      (electo
                        ? '<span class="veredicto si">Sí</span> llegó al consejo regional.'
                        : '<span class="veredicto no">No</span> llegó al consejo regional.');
    revelacion.hidden = false;
    b.focus({preventScroll:true});
    // Solo si la revelación quedó fuera de la pantalla la traemos a la vista,
    // y con el movimiento mínimo: nunca salta más allá de lo necesario.
    const caja_r = revelacion.getBoundingClientRect();
    const alto_v = window.innerHeight || document.documentElement.clientHeight;
    if (caja_r.bottom > alto_v || caja_r.top < 60) {
      revelacion.scrollIntoView({behavior:'smooth', block:'nearest'});
    }
  });

  boton.addEventListener('click', () => {
    sonido.timbre();
    caja.classList.add('electos-visibles');
    caja.classList.remove('elegida');
    remate.hidden = false;
    boton.disabled = true;
    boton.textContent = 'Los ocho están encendidos';
    // Lo llevamos de vuelta al comienzo de la papeleta, que es donde pasa la
    // cosa, y de ahí la página recorre la papeleta hacia abajo hasta el remate.
    const raiz = document.documentElement;
    caja.scrollIntoView({behavior: QUIETO ? 'auto' : 'smooth', block: 'start'});

    // Cada electo se enciende cuando asoma en pantalla, así que el lector los
    // va viendo prenderse a su propio ritmo mientras recorre la papeleta, en
    // vez de encontrarlos todos encendidos de antemano.
    if (QUIETO || !('IntersectionObserver' in window)) {
      caja.querySelectorAll('.cand.electo').forEach((e) => e.classList.add('destella'));
      return;
    }
    const ojo = new IntersectionObserver((entradas) => {
      entradas.forEach((e) => {
        if (!e.isIntersecting) return;
        ojo.unobserve(e.target);
        e.target.classList.add('destella');
      });
    }, {rootMargin: '-10% 0px -20% 0px'});
    caja.querySelectorAll('.cand.electo').forEach((e) => ojo.observe(e));

    // Y después baja sola, recorriendo la papeleta entera hasta el remate. Es
    // la única forma de que se vean los ocho: la papeleta mide tres pantallas
    // y desde arriba solo asoman los primeros tres.
    //
    // Se corta apenas el lector toca la rueda, el teclado o la pantalla. Una
    // página que no te devuelve el control es peor que una que no se mueve.
    const pasear = () => {
      // El CSS pide scroll suave para los enlaces internos, pero aquí es
      // veneno: con él, cada scrollTo abre su propia animación del navegador y
      // el recorrido se arrastra sin llegar nunca al final. Lo apagamos
      // mientras movemos la página nosotros y lo devolvemos al terminar.
      const suavidad = raiz.style.scrollBehavior;
      raiz.style.scrollBehavior = 'auto';

      const desde = window.scrollY;
      // Dónde tiene que terminar el recorrido: en el remate, no después.
      // Si el remate cabe entero en la pantalla, paramos antes, con su última
      // línea cerca del borde de abajo, para que quede él a la vista y no el
      // capítulo que viene detrás. Si no cabe, lo dejamos empezando arriba.
      const meta = () => {
        const r = remate.getBoundingClientRect();
        const alto = window.innerHeight || document.documentElement.clientHeight;
        const arriba = r.top + window.scrollY - 70;
        const entero = r.bottom + window.scrollY - alto + 36;
        return Math.min(arriba, entero);
      };
      const tramo = meta() - desde;
      let corte = false;
      const avisos = ['wheel', 'touchstart', 'keydown'];
      const parar = () => {
        corte = true;
        raiz.style.scrollBehavior = suavidad;
        avisos.forEach((ev) => window.removeEventListener(ev, parar));
      };
      if (tramo <= 0) { parar(); return; }

      // Unos 260 píxeles por segundo: a la velocidad de antes los ocho pasaban
      // encendiéndose más rápido de lo que se alcanzan a leer.
      const dura = Math.min(13000, Math.max(4200, tramo / 0.26));
      const t0 = performance.now();
      avisos.forEach((ev) => window.addEventListener(ev, parar, {passive: true}));

      // Velocidad pareja casi todo el camino, con una partida y una llegada
      // suaves. La curva de antes aceleraba justo en la mitad, que es donde
      // hay más electos que mirar.
      const R = 0.18;
      const curva = (k) => (
        k < R      ? (k * k) / (2 * R * (1 - R))
      : k > 1 - R  ? 1 - ((1 - k) * (1 - k)) / (2 * R * (1 - R))
                   : (k - R / 2) / (1 - R)
      );

      // El destino se recalcula en cada cuadro, porque la página respira
      // mientras baja: la revelación y el remate aparecen o se cierran y
      // empujan todo un poco. Calculándolo una sola vez, ese empujón se veía
      // como un tirón seco al final. Y el recorrido nunca pasa del remate:
      // esa es la última línea de la papeleta, no el capítulo siguiente.
      const paso = (t) => {
        if (corte) return;
        const k = Math.min(1, (t - t0) / dura);
        const destino = meta();
        if (destino <= window.scrollY) { parar(); return; }
        if (k >= 1) { window.scrollTo(0, destino); parar(); return; }
        window.scrollTo(0, Math.min(desde + (destino - desde) * curva(k), destino));
        requestAnimationFrame(paso);
      };
      requestAnimationFrame(paso);
    };

    // Esperamos a que el salto hacia arriba se quede quieto antes de arrancar.
    // Si medimos mientras el navegador sigue moviéndose, el tramo sale corto y
    // el recorrido se detiene a mitad de la papeleta.
    let antes = -1, vueltas = 0;
    const cuandoSeDetenga = () => {
      const ahora = window.scrollY;
      if ((ahora === antes && vueltas > 2) || vueltas > 40) { pasear(); return; }
      antes = ahora;
      vueltas += 1;
      setTimeout(cuandoSeDetenga, 60);
    };
    setTimeout(cuandoSeDetenga, 120);
  });
}

/* ---------------------------------------------------------------- 3. GRÁFICOS */
const GRAFICOS = ['vis_04'];

// Los que tienen las barras paradas, y por lo tanto una línea base desde la
// cual crecer. El unico grafico de Vega que queda, vis_04, las tiene acostadas, asi que por
// ahora nadie crece desde una línea base.
const COLUMNAS = new Set();

function mostrarGraficos() {
  if (typeof vegaEmbed !== 'function') {
    console.warn('vega-embed no cargó: los gráficos no se van a ver.');
    return;
  }
  const opciones = {actions:{export:true, source:false, compiled:false, editor:false}, renderer:'svg'};

  // Dibujar y animar son dos momentos distintos a propósito: el dibujo ocurre
  // temprano, para que nadie vea un gráfico en blanco, y el movimiento de las
  // columnas espera a que el gráfico entre en pantalla, que es cuando hay
  // alguien mirándolo.
  const miron = ('IntersectionObserver' in window) ? new IntersectionObserver((entradas) => {
    entradas.forEach((e) => {
      if (!e.isIntersecting) return;
      miron.unobserve(e.target);
      const rects = e.target.querySelectorAll('g.mark-rect');
      rects.forEach((g, i) => g.classList.add(i === 0 ? 'sube' : 'llega'));
      e.target.querySelectorAll('g.mark-text').forEach((g) => g.classList.add('llega'));
    });
  }, {rootMargin: '-12% 0px'}) : null;

  const dibujar = (id) => {
    const caja = document.getElementById(id);
    if (!caja) return;
    caja.classList.add('cargando');
    vegaEmbed('#' + id, 'datos/' + id + '.json', opciones)
      .then(() => {
        caja.classList.remove('cargando');
        // Ojo: Vega dibuja como rect tanto las barras como los tick de la
        // "raya negra", así que no sirve un selector por clase. Las barras son
        // el primer grupo, el de la capa 0; a los demás solo les damos una
        // aparición después, para que la raya llegue cuando la columna ya
        // terminó de subir. Solo los dos de columnas: el waffle es de cuadrados
        // y el de regiones tiene las barras acostadas.
        if (miron && COLUMNAS.has(id) && !QUIETO) miron.observe(caja);
      })
      .catch((err) => {
        caja.classList.remove('cargando');
        caja.innerHTML = '<p class="fuente">No se pudo mostrar este gráfico.</p>';
        console.warn('Falló el gráfico', id, err);
      });
  };

  // Los cuatro se dibujan apenas la página se calma, escalonados para no
  // trabarla, en vez de esperar a que el lector se acerque a cada uno. Así
  // nadie alcanza a ver el hueco en blanco mientras el gráfico se arma, que
  // parecía un error de la página. Tiempo hay de sobra: entre la animación de
  // entrada y la papeleta pasan varios segundos antes de llegar al primero.
  const arrancar = () => GRAFICOS.forEach((id, i) => setTimeout(() => dibujar(id), i * 220));
  if ('requestIdleCallback' in window) requestIdleCallback(arrancar, {timeout: 2200});
  else setTimeout(arrancar, 900);
}

/* ------------------------------------------------------- 3 bis. LOS 98, UNO A UNO
   Una marca por persona, agrupadas por el lugar del que venían. Son 98 marcas y
   escribirlas a mano en el HTML sería ilegible, así que se dibujan acá. La
   leyenda de al lado lleva los mismos números en texto, que es lo que lee quien
   no ve la rejilla. */
/* Los 246 duelos, una figura por lista. Antes esto era un gráfico de 246
   cuadraditos dibujado con Vega; el dibujo es el mismo, pero una persona se
   entiende sin leer la leyenda y un cuadrado no. */
/* Las quince personitas que acompanan al numero 15. Son las mismas figuras de
   los otros graficos, en blanco porque el bloque es verde. */
async function monitosDeLosQuince() {
  const caja = document.getElementById('monitos14');
  if (!caja) return;
  let gente = [];
  try {
    gente = await (await fetch('datos/los14.json')).json();
  } catch (e) {
    gente = Array.from({ length: 15 }, () => ({}));
  }
  gente.forEach((q, n) => {
    const m = document.createElement('i');
    m.style.setProperty('--i', n);
    if (q.n) {
      m.dataset.quien = q.n;
      m.dataset.donde = `${q.c} \u00b7 iba ${q.p}\u00b0 de ${q.t}`;
      m.tabIndex = 0;
    }
    caja.appendChild(m);
  });
  globoDeNombres(caja);
}

async function rejillaDeDuelos() {
  const caja = document.getElementById('d246');
  if (!caja) return;
  let listas;
  try {
    listas = await (await fetch('datos/duelos246.json')).json();
  } catch (e) {
    listas = [].concat(
      Array.from({ length: 161 }, () => ({ g: 'azul' })),
      Array.from({ length: 85 }, () => ({ g: 'verde' })),
    );
  }
  // Agrupadas por color, azules primero, en el mismo orden de la leyenda: la
  // proporcion se ve de un vistazo en vez de quedar moteada. Dentro de cada
  // bloque mantienen su orden por circunscripcion, de norte a sur.
  const orden = { azul: 0, verde: 1 };
  listas.sort((x, y) => orden[x.g] - orden[y.g]);

  const trozo = document.createDocumentFragment();
  listas.forEach((l) => {
    const m = document.createElement('i');
    m.className = l.g;
    m.style.setProperty('--i', trozo.childElementCount);
    if (l.n) {
      m.dataset.quien = l.n;
      m.dataset.donde = `${l.c} \u00b7 gan\u00f3 el duelo con ${l.v.toLocaleString('es-CL')} votos`;
      m.tabIndex = 0;
    }
    trozo.appendChild(m);
  });
  caja.appendChild(trozo);
  globoDeNombres(caja);
}

async function rejillaDeNoventaYOcho() {
  const caja = document.getElementById('d98');
  if (!caja) return;
  let gente;
  try {
    gente = await (await fetch('datos/los98.json')).json();
  } catch (e) {
    // Sin el archivo igual se dibuja la mancha, solo que sin nombres.
    gente = [].concat(
      Array.from({ length: 46 }, () => ({ g: 'dos' })),
      Array.from({ length: 24 }, () => ({ g: 'tres' })),
      Array.from({ length: 28 }, () => ({ g: 'atras' })),
    );
  }
  const trozo = document.createDocumentFragment();
  gente.forEach((q, n) => {
    const m = document.createElement('i');
    m.className = q.g;
    m.style.setProperty('--i', n);
    if (q.n) {
      m.dataset.quien = q.n;
      m.dataset.donde = `${q.c} · iba ${q.p}° de ${q.t}`;
      m.tabIndex = 0;
    }
    trozo.appendChild(m);
  });
  caja.appendChild(trozo);
  globoDeNombres(caja);
}

/* El globito que muestra de quién es cada figura. Uno solo para las 98, que se
   mueve: 98 globos escondidos serían 98 elementos de más en la página. */
function globoDeNombres(caja, etiqueta) {
  const ET = etiqueta || 'I';
  const globo = document.createElement('span');
  globo.className = 'globo';
  globo.hidden = true;
  caja.parentNode.appendChild(globo);

  const mostrar = (m) => {
    if (!m.dataset.quien) return;
    globo.innerHTML = `<b></b><span></span>`;
    globo.firstChild.textContent = m.dataset.quien;
    globo.lastChild.textContent = m.dataset.donde;
    globo.hidden = false;
    const c = caja.parentNode.getBoundingClientRect();
    const r = m.getBoundingClientRect();
    const x = r.left - c.left + r.width / 2;
    globo.style.left = `${Math.min(Math.max(x, 90), c.width - 90)}px`;
    globo.style.top = `${r.top - c.top - 10}px`;
  };
  const ocultar = () => { globo.hidden = true; };

  const suyo = (t) => (t.tagName === ET ? t : t.closest(ET));
  caja.addEventListener('mouseover', (e) => { const m = suyo(e.target); if (m) mostrar(m); });
  caja.addEventListener('mouseout', ocultar);
  caja.addEventListener('focusin', (e) => { const m = suyo(e.target); if (m) mostrar(m); });
  caja.addEventListener('focusout', ocultar);
}

/* ------------------------------------------------- MAPA ESQUEMATICO DE LAS 66 */
async function armarMapa() {
  const caja = document.getElementById('mapa66');
  if (!caja) return;
  let regiones;
  try {
    regiones = await (await fetch('datos/circ66.json')).json();
  } catch (e) {
    console.warn('No se pudo leer datos/circ66.json', e);
    return;
  }
  const tramo = (e) => (e <= 3 ? 't1' : e <= 5 ? 't2' : e <= 7 ? 't3' : e <= 9 ? 't4' : 't5');
  let n = 0;
  const trozo = document.createDocumentFragment();
  regiones.forEach((reg) => {
    const fila = document.createElement('div');
    fila.className = 'mapa-fila';
    const rot = document.createElement('span');
    rot.className = 'mapa-region';
    rot.textContent = reg.r;
    const celdas = document.createElement('div');
    celdas.className = 'mapa-celdas';
    reg.c.forEach((c) => {
      const b = document.createElement('b');
      b.className = tramo(c.e);
      b.textContent = c.e;
      b.style.setProperty('--i', n);
      b.dataset.quien = c.n;
      b.dataset.donde = `${reg.r} · elige ${c.e} ${c.e === 1 ? 'consejero' : 'consejeros'}`;
      b.tabIndex = 0;
      celdas.appendChild(b);
      n += 1;
    });
    fila.appendChild(rot);
    fila.appendChild(celdas);
    trozo.appendChild(fila);
  });
  caja.appendChild(trozo);
  globoDeNombres(caja, 'B');
}

/* ------------------------------------------------------------------ 4. FICHAS */
const pesos = (v) => (v === 0 ? '$0' : '$' + Number(v).toLocaleString('es-CL'));

async function armarFichas() {
  const caja = document.getElementById('fichas');
  if (!caja) return;
  let grupos;
  try {
    grupos = await (await fetch('datos/fichas.json')).json();
  } catch (e) {
    console.warn('No se pudo leer datos/fichas.json', e);
    return;
  }
  caja.innerHTML = grupos.map((g) => `
    <div class="ficha-grupo">
      ${g.titulo ? `<h3>${g.titulo}</h3>` : ''}
      ${g.fichas.map((f) => `
        <div class="ficha">
          <div class="ficha-tira" role="img"
               aria-label="Iba ${f.posicion}° entre los ${f.tamano} nombres de su lista">
            ${Array.from({ length: f.tamano }, (_, i) =>
              `<span class="ficha-casilla${i + 1 === f.posicion ? ' suya' : ''}"></span>`).join('')}
            <span class="ficha-tira-pie">${f.posicion}° de ${f.tamano}</span>
          </div>
          <div class="ficha-cuerpo">
            <p class="ficha-nombre">${f.nombre}</p>
            <p class="ficha-donde">${f.circunscripcion} · lista ${f.lista} · ${f.partido}</p>
            <ul class="ficha-datos">
              <li><b>${f.pct.toLocaleString('es-CL',{minimumFractionDigits:0,maximumFractionDigits:0})}%</b>de los votos de su lista</li>
              <li><b>${f.gasto_texto || pesos(f.gasto)}</b>${f.gasto_pie || 'gasto declarado'}</li>
            </ul>
            <p class="ficha-texto">${f.texto}</p>
          </div>
        </div>`).join('')}
    </div>`).join('');
}

/* -------------------------------------------------------------- 5. MOVIMIENTO
   Tres efectos, todos opcionales: si el sistema pide menos animación (la
   preferencia "reducir movimiento" del sistema operativo) no se arma ninguno y
   la página queda quieta, con todo visible. La clase js-anim es la que permite
   esconder los bloques antes de que entren: si el script falla, no se agrega y
   el texto nunca queda invisible.
   ------------------------------------------------------------------------- */
const QUIETO = window.matchMedia &&
               window.matchMedia('(prefers-reduced-motion: reduce)').matches;

/* La cortina de entrada: un taco de calendario que pierde hojas hacia atrás,
   desde el mes de hoy hasta el día de la elección, y después la pantalla se
   corre hacia arriba.
   El ritmo tiene tres tiempos a propósito: las primeras hojas caen lento, para
   que se entienda que el calendario va al revés; las del medio vuelan, que es
   lo que hace sentir que pasó harto tiempo; y las últimas vuelven a frenar,
   para llegar a la fecha sin sobresalto.
   La cortina se crea acá, no está en el HTML: si este script falla, no hay
   cortina y el reportaje se ve completo. Es la única forma segura de hacerlo,
   porque una cortina que se quede pegada dejaría la página en blanco.      */
function cortinaDeEntrada() {
  if (QUIETO) return;
  // Con #intro al final de la dirección la cortina se muestra siempre, aunque
  // ya se haya visto. Sirve para revisarla sin tener que abrir pestaña nueva.
  const forzar = location.hash === '#intro' || location.search.indexOf('intro') > -1;
  if (!forzar) {
    try { if (sessionStorage.getItem('cortina-vista') === '1') return; } catch (e) {}
  }

  const MESES = ['enero','febrero','marzo','abril','mayo','junio','julio',
                 'agosto','septiembre','octubre','noviembre','diciembre'];

  // los pasos: del mes de hoy hacia atrás hasta octubre de 2024
  const pasos = [];
  const hoy = new Date();
  let a = hoy.getFullYear(), m = hoy.getMonth();
  while (a > 2024 || (a === 2024 && m > 9)) {
    pasos.push({mes: MESES[m], anio: a});
    m -= 1;
    if (m < 0) { m = 11; a -= 1; }
  }
  if (pasos.length < 3) return;            // sin viaje que mostrar

  const hojaMes = (p) => '<span class="hoja-mes">' + p.mes + '</span>' +
                         '<span class="hoja-anio">' + p.anio + '</span>';
  const hojaFinal = '<span class="hoja-dia">sábado</span>' +
                    '<span class="hoja-numero">26</span>' +
                    '<span class="hoja-anio">octubre 2024</span>';

  const cortina = document.createElement('div');
  cortina.className = 'cortina';
  cortina.setAttribute('role', 'presentation');
  cortina.innerHTML =
    '<p class="cortina-rotulo">Elecciones de consejeros regionales</p>' +
    '<p class="cortina-rumbo"><span class="flecha" aria-hidden="true">&#8592;</span>Volvamos atrás</p>' +
    '<div class="calendario"><div class="hoja" id="hoja">' + hojaMes(pasos[0]) + '</div></div>' +
    '<div class="cortina-barra"><i id="cortina-barra"></i></div>' +
    '<button class="cortina-saltar" type="button">Saltar</button>';
  document.body.appendChild(cortina);
  document.documentElement.classList.add('con-cortina');

  const taco  = cortina.querySelector('.calendario');
  const hoja  = cortina.querySelector('#hoja');
  const barra = cortina.querySelector('#cortina-barra');
  let terminada = false, i = 0, reloj = null;

  const cerrar = () => {
    if (terminada) return;
    terminada = true;
    clearTimeout(reloj);
    if (!forzar) { try { sessionStorage.setItem('cortina-vista', '1'); } catch (e) {} }
    cortina.classList.add('se-va');
    document.documentElement.classList.remove('con-cortina');
    setTimeout(() => cortina.remove(), 700);
  };

  // se salta con lo que sea
  ['click','keydown','wheel','touchstart'].forEach((ev) =>
    window.addEventListener(ev, cerrar, {once:true, passive:true}));

  // cuánto se queda cada hoja antes de que la arranquen
  // El medio reparte un tiempo fijo entre las hojas que haya, así la cortina
  // dura lo mismo hoy que en dos años. Si no, crece un mes cada mes: en
  // diciembre de 2026 son 26 hojas y en 2029 serían más de 60.
  const medio = Math.min(190, Math.max(110, Math.round(2800 / Math.max(1, pasos.length - 7))));
  const espera = (i) => {
    const quedan = pasos.length - i;
    if (i < 3) return 560;                       // las primeras, para leerlas
    if (quedan <= 4) return 300 + (5 - quedan) * 80;  // frenando al llegar
    return medio;                                // el medio, legible hoja a hoja
  };

  // Arranca la hoja de encima: cae hacia atrás mientras aparece la de abajo.
  // La caída dura un poco más que la espera, nunca mucho más: si la caída es
  // larga y las hojas se suceden rápido, quedan diez hojas cayendo a la vez y
  // no se ve un calendario, se ve una mancha. Era el problema del primer
  // intento.
  const arrancar = (contenido, esFinal, dura) => {
    const caida = Math.round(dura * 1.5);
    const cayendo = hoja.cloneNode(true);
    cayendo.removeAttribute('id');
    cayendo.classList.add('cae');
    cayendo.style.animationDuration = caida + 'ms';
    taco.appendChild(cayendo);
    setTimeout(() => cayendo.remove(), caida + 60);
    hoja.innerHTML = contenido;
    if (esFinal) hoja.classList.add('final');
  };

  const pasar = () => {
    if (terminada) return;
    i += 1;
    barra.style.width = Math.min(100, (i / pasos.length) * 100).toFixed(1) + '%';
    if (i < pasos.length) {
      arrancar(hojaMes(pasos[i]), false, espera(i));
      reloj = setTimeout(pasar, espera(i));
      return;
    }
    arrancar(hojaFinal, true, 320);              // la hoja del día de la elección
    barra.style.width = '100%';
    reloj = setTimeout(cerrar, 1900);            // tiempo para leerla
  };
  reloj = setTimeout(pasar, 340);

  // Red de seguridad: pase lo que pase, a los 18 segundos la cortina se va.
  setTimeout(cerrar, 18000);
}

/* Los signos de peso que suben por detrás del texto en los capítulos de la
   plata. Cada uno sale con su propio tamaño, velocidad, opacidad y vaivén, y
   arranca con un desfase negativo para que al cargar la página ya estén
   repartidos por toda la franja en vez de salir todos juntos desde abajo.
   Cuando el lector entra al capítulo suena una moneda, una sola vez, y solo
   si el sonido está encendido en la barra de arriba.                        */
/* La misma idea que la lluvia de pesos, pero cayendo: el lápiz con que se
   marca la papeleta, detrás del capítulo donde contamos cómo lo hicimos. */
// Dos lluvias con la misma mecánica: lápices en la portada y en el método,
// signos de interrogación en Reflexiones, que es el capítulo que abre preguntas
// en vez de cerrarlas.
const LLUVIAS = [
  {banda:'.banda-lapices',   capa:'lapices',   pieza:'lapiz',    signo:'',  cada:140, min:12, max:26, tam:[15, 16], op:[0.13, 0.14], giro:20, vuelta:[120, 300]},
  // Un signo girando sobre sí mismo deja de leerse como signo, así que estos
  // bajan casi derechos, con un vaivén apenas.
  {banda:'.banda-preguntas', capa:'preguntas', pieza:'pregunta', signo:'?', cada:80,  min:13, max:20, tam:[20, 18], op:[0.17, 0.16], giro:10, vuelta:[-18, 36]},
  // La marca del voto, en el capitulo donde se explica como se cuentan.
  {banda:'.banda-marcas',    capa:'marcas',    pieza:'marca',    signo:'\u2715', cada:110, min:14, max:22, tam:[16, 15], op:[0.14, 0.13], giro:14, vuelta:[-30, 44]},
];

function lluviaDeLapices() {
  if (QUIETO) return;
  const sembrar = (banda, tipo) => {
    const vieja = banda.querySelector(':scope > .' + tipo.capa);
    if (vieja) vieja.remove();
    const alto = banda.offsetHeight;
    if (!alto) return;
    const capa = document.createElement('div');
    capa.className = tipo.capa;
    capa.setAttribute('aria-hidden', 'true');
    const cuantos = Math.max(tipo.min, Math.min(tipo.max, Math.round(alto / tipo.cada)));
    for (let i = 0; i < cuantos; i++) {
      const l = document.createElement('span');
      l.className = tipo.pieza;
      const ancho = tipo.tam[0] + Math.random() * tipo.tam[1];
      const dura  = 13 + Math.random() * 14;
      if (tipo.signo) l.textContent = tipo.signo;
      l.style.left              = (Math.random() * 94).toFixed(1) + '%';
      if (tipo.signo) {
        l.style.fontSize = ancho.toFixed(0) + 'px';
      } else {
        l.style.width  = ancho.toFixed(0) + 'px';
        l.style.height = (ancho * 28 / 24).toFixed(0) + 'px';
      }
      l.style.animationDuration = dura.toFixed(1) + 's';
      l.style.animationDelay    = (-Math.random() * dura).toFixed(1) + 's';
      l.style.setProperty('--op',        (tipo.op[0] + Math.random() * tipo.op[1]).toFixed(2));
      l.style.setProperty('--vaiven',    ((Math.random() * 2 - 1) * 60).toFixed(0) + 'px');
      l.style.setProperty('--giro',      (Math.random() * tipo.giro * 2 - tipo.giro).toFixed(0) + 'deg');
      l.style.setProperty('--vuelta',    (tipo.vuelta[0] + Math.random() * tipo.vuelta[1]).toFixed(0) + 'deg');
      l.style.setProperty('--recorrido', (alto + 200) + 'px');
      capa.appendChild(l);
    }
    banda.insertBefore(capa, banda.firstChild);
  };

  const sembrarTodas = () => LLUVIAS.forEach((tipo) => {
    document.querySelectorAll(tipo.banda).forEach((b) => sembrar(b, tipo));
  });
  sembrarTodas();
  let espera;
  window.addEventListener('resize', () => {
    clearTimeout(espera);
    espera = setTimeout(sembrarTodas, 260);
  });
}

function lluviaDePesos() {
  if (QUIETO) return;
  const bandas = document.querySelectorAll('.banda-plata');
  if (!bandas.length) return;

  const sembrar = (banda) => {
    const vieja = banda.querySelector(':scope > .lluvia');
    if (vieja) vieja.remove();
    const alto = banda.offsetHeight;
    if (!alto) return;
    const capa = document.createElement('div');
    capa.className = 'lluvia';
    capa.setAttribute('aria-hidden', 'true');
    const cuantos = Math.max(16, Math.min(36, Math.round(alto / 105)));
    for (let i = 0; i < cuantos; i++) {
      const p = document.createElement('span');
      p.className = 'peso';
      p.textContent = '$';
      const dura = 14 + Math.random() * 15;
      p.style.left              = (Math.random() * 95).toFixed(1) + '%';
      p.style.fontSize          = (16 + Math.random() * 30).toFixed(0) + 'px';
      p.style.animationDuration = dura.toFixed(1) + 's';
      p.style.animationDelay    = (-Math.random() * dura).toFixed(1) + 's';
      p.style.setProperty('--op',        (0.20 + Math.random() * 0.20).toFixed(2));
      p.style.setProperty('--vaiven',    ((Math.random() * 2 - 1) * 55).toFixed(0) + 'px');
      p.style.setProperty('--recorrido', (alto + 220) + 'px');
      capa.appendChild(p);
    }
    banda.insertBefore(capa, banda.firstChild);
  };

  bandas.forEach(sembrar);

  // si cambia el alto de la ventana, el recorrido queda corto: se rehace
  let espera;
  window.addEventListener('resize', () => {
    clearTimeout(espera);
    espera = setTimeout(() => bandas.forEach(sembrar), 250);
  });

  // la moneda, una vez por capítulo
  if (!('IntersectionObserver' in window)) return;
  const oido = new IntersectionObserver((entradas) => {
    entradas.forEach((e) => {
      if (!e.isIntersecting) return;
      oido.unobserve(e.target);
      sonido.moneda();
    });
  }, {threshold: 0.25});
  bandas.forEach((b) => oido.observe(b));
}

/* Cada bloque entra cuando el lector llega a él. */
function entradaDeBloques() {
  if (QUIETO || !('IntersectionObserver' in window)) return;
  const bloques = [];
  document.querySelectorAll('.capitulo, .cierre, .remate').forEach((cap) => {
    cap.querySelectorAll(':scope > *').forEach((el) => {
      if (el.classList.contains('capitulo-num')) return;   // ese flota aparte
      bloques.push(el);
    });
  });
  if (!bloques.length) return;

  document.documentElement.classList.add('js-anim');
  bloques.forEach((el) => el.classList.add('revelar'));

  // El observador avisa del estado de cada bloque apenas se le encarga, esté
  // o no en pantalla. Que haya avisado alguna vez es la señal de que funciona.
  let contesto = false;

  const ojo = new IntersectionObserver((entradas) => {
    contesto = true;
    entradas.forEach((e) => {
      if (!e.isIntersecting) return;
      e.target.classList.add('a-la-vista');
      ojo.unobserve(e.target);
    });
  }, {threshold: 0.08, rootMargin: '0px 0px -6% 0px'});
  bloques.forEach((el) => ojo.observe(el));

  // Red de seguridad: si a los tres segundos el observador no ha contestado
  // nada, no funciona en este navegador. Sacamos el efecto y queda todo
  // visible. Vale más un reportaje sin animación que un reportaje en blanco.
  //
  // Lo que miramos es si contestó, no si algún bloque ya se mostró. Antes
  // mirábamos lo segundo, y eso rompía la página entera para quien se quedaba
  // mirando la papeleta más de tres segundos: como el primer capítulo todavía
  // no había entrado en pantalla, la red creía que el observador estaba roto
  // y apagaba todas las animaciones del reportaje de una vez.
  setTimeout(() => {
    if (!contesto) {
      document.documentElement.classList.remove('js-anim');
      console.warn('La entrada de bloques no funcionó: se muestra todo sin animación.');
    }
  }, 3000);
}

/* Las cifras marcadas con data-contar suben desde cero al entrar en pantalla.
   El valor final es el que ya dejó ponerCifras(), así que esto no inventa
   ningún número: solo lo recorre. */
function cifrasQueSeCuentan() {
  const cifras = document.querySelectorAll('[data-contar]');
  if (!cifras.length) return;
  if (QUIETO || !('IntersectionObserver' in window)) return;

  const contar = (el) => {
    const destino = Number(String(el.textContent).replace(/\./g, '').replace(',', '.'));
    if (!isFinite(destino)) return;
    const fmt = formatos[el.dataset.formato || 'entero'] || formatos.entero;
    const dura = 900;
    const inicio = performance.now();
    const fin = () => { el.textContent = fmt(destino); };
    const paso = (ahora) => {
      const t = Math.min((ahora - inicio) / dura, 1);
      const suave = 1 - Math.pow(1 - t, 3);          // termina despacio
      el.textContent = fmt(destino * suave);
      if (t < 1) requestAnimationFrame(paso); else fin();
    };
    requestAnimationFrame(paso);
    // Red de seguridad: si el navegador deja de dar cuadros (pestaña en
    // segundo plano, por ejemplo) la cifra quedaría congelada en un número
    // falso. Esto la deja siempre en su valor real.
    setTimeout(fin, dura + 500);
  };

  const ojo = new IntersectionObserver((entradas) => {
    entradas.forEach((e) => {
      if (!e.isIntersecting) return;
      contar(e.target);
      ojo.unobserve(e.target);
    });
  }, {threshold: 0.9});
  cifras.forEach((el) => ojo.observe(el));
}

/* Las barras de la regla de 435 listas crecen cuando el lector llega a ellas.
   El ancho sale de la misma cifra del JSON que el porcentaje de al lado, así
   que la barra no puede quedar desalineada con el número que la acompaña. */
async function barrasQueCrecen(cifras) {
  const barras = document.querySelectorAll('[data-barra]');
  if (!barras.length) return;

  // el ancho real, leído del dato
  barras.forEach((b) => {
    const v = cifras && cifras[b.dataset.barra];
    if (typeof v === 'number') b.dataset.ancho = v + '%';
    else b.dataset.ancho = b.style.width;       // respaldo: lo que trae el HTML
  });

  // La raya del azar y el tramo que se pasa salen de las mismas cifras que las
  // barras, para que no puedan quedar descuadrados con ellas.
  const corteDe = (b) => {
    const k = b.dataset.corte;
    const v = k && cifras && cifras[k];
    return typeof v === 'number' ? v : null;
  };
  const colocarRaya = () => {
    const b = document.querySelector('.regla-barra[data-corte]');
    const raya = document.querySelector('.regla-corte');
    const c = b && corteDe(b);
    if (raya && typeof c === 'number') raya.style.left = c + '%';
  };
  colocarRaya();

  if (QUIETO || !('IntersectionObserver' in window)) {
    barras.forEach((b) => { b.style.width = b.dataset.ancho; });
    return;
  }

  // La barra de "lo que pasó" se detiene un instante en la raya del azar, que
  // es donde debería haber terminado, y recién después sigue de largo. Ese
  // tirón es el hallazgo del capítulo, así que se mira en vez de leerse.
  const pintar = (b) => {
    const c = corteDe(b);
    if (c === null) { b.style.width = b.dataset.ancho; return; }
    b.style.transitionDuration = '.55s';
    b.style.width = c + '%';
    setTimeout(() => {
      b.style.transitionDuration = '.8s';
      b.style.width = b.dataset.ancho;
    }, 880);
  };
  barras.forEach((b) => { b.style.width = '0%'; });

  // Ojo: una barra en 0% no tiene superficie, y un elemento sin superficie
  // nunca "entra" en pantalla para el observador. Por eso vigilamos el bloque
  // que las contiene, que sí tiene tamaño, y al entrar pintamos las suyas.
  const grupos = new Map();
  barras.forEach((b) => {
    const ancla = b.closest('.regla') || b.parentElement;
    if (!grupos.has(ancla)) grupos.set(ancla, []);
    grupos.get(ancla).push(b);
  });

  const ojo = new IntersectionObserver((entradas) => {
    entradas.forEach((e) => {
      if (!e.isIntersecting) return;
      ojo.unobserve(e.target);
      (grupos.get(e.target) || []).forEach(pintar);
    });
  }, {threshold: 0.25});
  grupos.forEach((_, ancla) => ojo.observe(ancla));

  // Red de seguridad: una barra que se quede en cero sería un gráfico falso.
  setTimeout(() => barras.forEach((b) => {
    if (b.style.width === '0%') pintar(b);
  }), 6000);
}

/* El número gigante del capítulo se mueve más lento que la página. */
function numerosQueFlotan() {
  if (QUIETO) return;
  const numeros = Array.from(document.querySelectorAll('.capitulo-num'));
  if (!numeros.length) return;
  let pedido = false;
  const mover = () => {
    pedido = false;
    const alto = window.innerHeight;
    numeros.forEach((n) => {
      const caja = n.getBoundingClientRect();
      if (caja.bottom < -200 || caja.top > alto + 200) return;
      const avance = (caja.top - alto / 2) / alto;     // -0.5 arriba, +0.5 abajo
      n.style.transform = 'translateY(' + (avance * 26).toFixed(1) + 'px)';
    });
  };
  const pedir = () => { if (!pedido) { pedido = true; requestAnimationFrame(mover); } };
  window.addEventListener('scroll', pedir, {passive:true});
  window.addEventListener('resize', pedir);
  mover();

}


/* ------------------------------------- el libro de las fuentes, que se abre
   La tapa se arma acá y no en el HTML a propósito: si el script no corre, las
   fuentes se ven como una lista normal en vez de quedar tapadas por una tapa
   que nunca se abriría. */
function libroDeFuentes() {
  const libro = document.getElementById('libro');
  if (!libro || QUIETO || !('IntersectionObserver' in window)) return;

  const tapa = document.createElement('div');
  tapa.className = 'libro-tapa';
  tapa.setAttribute('aria-hidden', 'true');
  const n = libro.querySelectorAll('.fuentes > li').length;
  tapa.innerHTML = '<b>Fuentes</b><i>' + n + ' fuentes oficiales</i>';
  libro.classList.add('con-tapa');
  libro.appendChild(tapa);

  // El título del capítulo y el de la tapa dicen lo mismo, así que mientras el
  // libro está cerrado mostramos solo el de la tapa. Al abrirse reaparece el
  // de arriba, que es el que queda como encabezado de la sección. Se esconde
  // sin sacarlo del flujo para que nada salte de lugar.
  const titulo = libro.previousElementSibling;
  const hayTitulo = titulo && titulo.tagName === 'H3';
  if (hayTitulo) titulo.classList.add('tapado');

  const ojo = new IntersectionObserver((entradas) => {
    entradas.forEach((e) => {
      if (!e.isIntersecting) return;
      ojo.unobserve(e.target);
      abrir();
    });
  }, {rootMargin: '-25% 0px -25% 0px'});

  // La tapa espera un momento con el libro ya en pantalla antes de abrirse. Si
  // se abre apenas asoma, el lector llega cuando ya está abierto y nunca ve el
  // libro cerrado.
  let abriendo = false;
  const abrir = () => {
    if (abriendo) return;
    abriendo = true;
    setTimeout(() => {
      libro.classList.add('abierto');
      // El titulo de la seccion aparece cuando la tapa ya termino de girar.
      // A mitad del giro se veian los dos titulos a la vez.
      if (hayTitulo) setTimeout(() => titulo.classList.remove('tapado'), 1800);
    }, 750);
  };
  ojo.observe(libro);

  // Red de seguridad: si por lo que sea el observador no llega a disparar, la
  // tapa se abre igual y nadie se queda sin ver las fuentes.
  setTimeout(abrir, 9000);
}

/* ------------------------------------------------------------------- AVANCE */
function barraAvance() {
  const barra = document.getElementById('avance');
  const nav   = document.getElementById('barra-nav');
  const pasos = nav ? [...nav.querySelectorAll('.barra-paso')].map((a) => ({
    enlace: a,
    destino: document.querySelector(a.getAttribute('href')),
  })).filter((p) => p.destino) : [];

  let aqui = null;
  const pintar = () => {
    if (barra) {
      const alto = document.documentElement.scrollHeight - window.innerHeight;
      barra.style.width = (alto > 0 ? (window.scrollY / alto) * 100 : 0) + '%';
    }
    if (!pasos.length) return;
    // Manda la última sección que ya pasó el primer tercio de la pantalla: es
    // la que el lector tiene delante, no la que recién asoma por abajo.
    const linea = (window.innerHeight || 700) / 3;
    let actual = pasos[0];
    pasos.forEach((p) => {
      if (p.destino.getBoundingClientRect().top <= linea) actual = p;
    });
    if (actual === aqui) return;
    if (aqui) aqui.enlace.classList.remove('aqui');
    actual.enlace.classList.add('aqui');
    aqui = actual;
    // La tira se desliza sola para que la sección encendida quede a la vista
    // en pantallas angostas, donde no caben las nueve.
    if (nav.scrollWidth > nav.clientWidth + 4) {
      // offsetLeft mide desde la barra, no desde la tira, así que el centro
      // se saca de la posición en pantalla de una y de otra.
      const e = actual.enlace.getBoundingClientRect();
      const t = nav.getBoundingClientRect();
      nav.scrollTo({
        left: nav.scrollLeft + (e.left - t.left) - (nav.clientWidth - e.width) / 2,
        behavior: QUIETO ? 'auto' : 'smooth',
      });
    }
  };
  window.addEventListener('scroll', pintar, {passive:true});
  window.addEventListener('resize', pintar);
  pintar();
}

/* ------------------------------------------- nada de palabras solas al final
   Una palabra sola en la última línea de un párrafo es una viuda, y en texto
   justificado se nota el doble. Se arregla pegando las dos últimas palabras
   con un espacio duro, que es lo que se hace en imprenta.

   Solo tocamos el último nodo de texto, y solo si las dos últimas palabras
   caen dentro de él. El primer intento envolvía el final del párrafo en un
   trozo que no se parte, y cuando ese final era una frase destacada completa
   el trozo medía más que la columna, se salía de la banda y la banda, que
   recorta lo que se sale, se la comía entera. Mejor arreglar menos párrafos
   que romper uno. */
function sinPalabrasSueltas() {
  const donde = '.capitulo p, .capitulo li, .grafico figcaption p, .ficha-texto, .bajada';
  document.querySelectorAll(donde).forEach((el) => {
    const paseo = document.createTreeWalker(el, NodeFilter.SHOW_TEXT);
    let ultimo = null, n;
    while ((n = paseo.nextNode())) if (n.textContent.trim()) ultimo = n;
    if (!ultimo) return;
    if ((ultimo.textContent.match(/\S+/g) || []).length < 2) return;
    ultimo.textContent = ultimo.textContent.replace(/\s+(\S+\s*)$/, '\u00A0$1');
  });
}

/* --------------------------------------------------------------------- ARRANQUE */
(async function arrancar() {
  // La cortina va primero, antes de pedir ningún dato. Si se llama al final,
  // como estaba, el lector ve la página desnuda durante el tiempo que tardan
  // en llegar los nueve archivos de datos, y recién entonces le cae encima el
  // calendario. Son unos 700 milisegundos en una conexión buena y bastante más
  // en una mala. Puesta acá, la cortina está arriba desde el primer momento y
  // todo lo demás se construye detrás de ella.
  //
  // Va envuelta porque ahora es lo primero: si fallara, lo que viene después
  // tiene que armarse igual. Sin la cortina el reportaje se lee completo; sin
  // la papeleta, no.
  try { cortinaDeEntrada(); } catch (e) { console.warn('La cortina no pudo abrirse.', e); }

  const cifras = await ponerCifras();
  await armarPapeleta();
  await monitosDeLosQuince();
  await rejillaDeDuelos();
  await armarMapa();
  await rejillaDeNoventaYOcho();
  await rejillaDeLaResta();
  await armarFichas();
  armarListaDeDos();
  repartirListas(cifras);
  sinPalabrasSueltas();
  libroDeFuentes();
  mostrarGraficos();
  barraAvance();
  interruptorSonido();
  entradaDeBloques();
  lluviaDePesos();
  lluviaDeLapices();
  cifrasQueSeCuentan();
  barrasQueCrecen(cifras);
  numerosQueFlotan();
})();

/* ------------------------------------------------- la resta del capitulo 6
   Un cuadrito por lista: primero se apartan las 58 que encabeza un consejero
   en ejercicio y despues se ve como se reparten las que quedan.                 */
async function rejillaDeLaResta() {
  const caja = document.getElementById('resta-sin-inc');
  if (!caja) return;
  let listas;
  try {
    listas = await (await fetch('datos/resta_sin_inc.json')).json();
  } catch (e) {
    listas = [].concat(
      Array.from({ length: 251 }, () => ({ g: 'gana' })),
      Array.from({ length: 126 }, () => ({ g: 'pierde' })),
    );
  }
  // 27 columnas por 13 filas = 351 justos, sin ninguna figura suelta al final.
  const orden = { gana: 0, pierde: 1 };
  listas.sort((x, y) => orden[x.g] - orden[y.g]);
  const trozo = document.createDocumentFragment();
  listas.forEach((l) => {
    const m = document.createElement('i');
    m.className = l.g;
    m.style.setProperty('--i', trozo.childElementCount);
    if (l.n) {
      m.dataset.quien = `Lista ${l.l} de ${l.c}`;
      m.dataset.donde = `la gan\u00f3 ${l.n}, que iba ${l.p}\u00b0, con `
        + `${l.v.toLocaleString('es-CL')} votos`;
      m.tabIndex = 0;
    }
    trozo.appendChild(m);
  });
  caja.appendChild(trozo);
  globoDeNombres(caja);
}


/* Las descargas de la caja "Llévate los datos".
   En GitHub Pages el enlace normal basta. Dentro del visor de artifacts los
   enlaces con download no hacen nada, así que ahí el archivo se entrega por la
   vía que el visor sí permite. Si ninguna de las dos está, el enlace se queda
   quieto y no promete algo que no va a pasar. */
(async function descargasDeLaCaja() {
  const enlaces = document.querySelectorAll('.descargas a[download]');
  if (!enlaces.length) return;
  let entrega = null;
  try {
    entrega = window.claude && typeof window.claude.use === 'function'
      ? await window.claude.use('downloads')
      : null;
  } catch (e) { entrega = null; }
  if (!entrega) return;            // Pages: el enlace normal funciona solo
  enlaces.forEach((a) => {
    a.addEventListener('click', async (ev) => {
      ev.preventDefault();
      const nombre = a.getAttribute('href').split('/').pop();
      const antes = a.textContent;
      try {
        const r = await fetch(a.getAttribute('href'));
        if (!r.ok) throw new Error(r.status);
        await entrega.save({ filename: nombre, data: await r.blob() });
      } catch (e) {
        a.textContent = 'No se pudo descargar';
        setTimeout(() => { a.textContent = antes; }, 2600);
      }
    });
  });
})();
