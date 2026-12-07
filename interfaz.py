import config

def obtener_html_interfaz() -> str:
    opciones_carreras = "".join([f'<option value="{prog}">{prog}</option>' for prog in config.PROGRAMAS_INGENIERIA_UAO])

    # Bloques de Hard Skills Categorizados por Temática
    bloques_hard_skills = ""
    for categoria, skills in sorted(config.HARD_SKILLS_POR_CATEGORIA.items()):
        checkboxes = "".join([
            f'<label class="hard-skill-item flex items-center space-x-2 cursor-pointer hover:bg-slate-100 p-1.5 rounded transition-colors">'
            f'<input type="checkbox" name="hard_skills" value="{s}" class="accent-blue-950 rounded">'
            f'<span class="truncate text-xs text-slate-700 font-medium">{s}</span></label>'
            for s in skills
        ])

        bloques_hard_skills += f"""
        <div class="categoria-bloque border-b border-slate-200 pb-3 mb-3 last:border-0">
            <div class="flex justify-between items-center mb-1.5">
                <h4 class="text-[11px] font-bold text-blue-950 uppercase tracking-wider">📁 {categoria}</h4>
                <span class="text-[10px] bg-slate-200 text-slate-600 px-1.5 py-0.5 rounded-full font-semibold">{len(skills)}</span>
            </div>
            <div class="grid grid-cols-1 sm:grid-cols-2 md:grid-cols-3 gap-1.5">
                {checkboxes}
            </div>
        </div>
        """

    # Checkboxes para Soft Skills (WEF)
    soft_checkboxes = "".join([
        f'<label class="flex items-center space-x-2 cursor-pointer hover:bg-slate-100 p-1.5 rounded transition-colors">'
        f'<input type="checkbox" name="soft_skills" value="{s}" class="accent-blue-950 rounded">'
        f'<span class="truncate text-xs text-slate-700 font-medium">{s}</span></label>'
        for s in config.CATALOGO_SOFT_SKILLS
    ])

    html_template = """<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Sistema ATS - Evaluación UAO</title>
  <script src="https://cdn.tailwindcss.com"></script>
</head>
<body class="bg-slate-100 font-sans p-4 md:p-8">
  <div class="max-w-4xl mx-auto bg-white rounded-xl shadow-xl border border-slate-200 overflow-hidden">

    <div class="bg-blue-950 text-white p-6 border-b-4 border-blue-900">
      <span class="text-xs font-bold text-blue-300 uppercase tracking-widest">Universidad Autónoma de Occidente</span>
      <h1 class="text-2xl font-bold mt-1">Formulario de Diagnóstico de Talento</h1>
    </div>

    <form id="tesisForm" class="p-6 space-y-6" onsubmit="procesarFormulario(event)">
      <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
        <div>
          <label class="block text-xs font-bold uppercase text-slate-700 mb-1">Nombre del Estudiante *</label>
          <input type="text" id="nombre" required placeholder="Ej. Ana María Gómez" class="w-full p-2.5 border border-slate-300 rounded-lg text-sm focus:ring-2 focus:ring-blue-900 focus:outline-none">
        </div>
        <div>
          <label class="block text-xs font-bold uppercase text-slate-700 mb-1">Programa de Ingeniería UAO *</label>
          <select id="carrera" required class="w-full p-2.5 border border-slate-300 rounded-lg text-sm bg-white focus:ring-2 focus:ring-blue-900 focus:outline-none">
            <option value="" disabled selected>Seleccione su programa...</option>
            __OPCIONES_CARRERAS__
          </select>
        </div>
      </div>

      <!-- Hard Skills Categorizadas por Temática -->
      <div>
        <div class="flex justify-between items-center mb-2">
          <label class="block text-xs font-bold uppercase text-slate-700">Habilidades Técnicas (__TOTAL_HARD__ Opciones por Temática)</label>
          <span class="text-[11px] text-blue-900 font-bold" id="count-hard">0 seleccionadas</span>
        </div>
        <input type="text" id="search-hard" onkeyup="filtrarHardSkills()" placeholder="🔍 Buscar habilidad o temática (ej. Python, PLC, MLOps, UX/UI...)" class="w-full mb-2 p-2 border border-slate-300 rounded-lg text-xs focus:ring-2 focus:ring-blue-900 focus:outline-none">
        <div id="container-hard" class="p-3 bg-slate-50 border rounded-lg max-h-80 overflow-y-auto">
          __BLOQUES_HARD__
        </div>
      </div>

      <!-- Soft Skills (WEF) -->
      <div>
        <div class="flex justify-between items-center mb-2">
          <label class="block text-xs font-bold uppercase text-slate-700">Habilidades Blandas (Basado en World Economic Forum)</label>
          <span class="text-[11px] text-blue-900 font-bold" id="count-soft">0 seleccionadas</span>
        </div>
        <div id="container-soft" class="grid grid-cols-1 sm:grid-cols-2 gap-1.5 p-3 bg-slate-50 border rounded-lg max-h-52 overflow-y-auto">
          __SOFT_CHECKBOXES__
        </div>
      </div>

      <!-- PDF CV Upload -->
      <div class="border-2 border-dashed border-slate-300 rounded-lg p-4 bg-slate-50 text-center">
        <label class="block text-xs font-bold uppercase text-slate-700 mb-1">Cargar Hoja de Vida en PDF (Opcional - Detección Automática)</label>
        <input type="file" id="archivo_cv" accept=".pdf" class="block w-full text-xs text-slate-500 file:mr-4 file:py-2 file:px-4 file:rounded-lg file:border-0 file:bg-blue-950 file:text-white cursor-pointer hover:file:bg-blue-900">
      </div>

      <button type="submit" class="w-full bg-blue-950 hover:bg-blue-900 text-white font-bold py-3 rounded-lg uppercase tracking-wider text-sm shadow transition-colors">
        Procesar Solicitud y Generar Respuestas
      </button>
    </form>

    <div id="respuesta" class="hidden p-6 bg-slate-50 border-t space-y-4"></div>
  </div>

  <script>
    function filtrarHardSkills() {
      const query = document.getElementById('search-hard').value.toLowerCase();
      const bloques = document.querySelectorAll('.categoria-bloque');

      bloques.forEach(bloque => {
        const items = bloque.querySelectorAll('.hard-skill-item');
        let coincidenciasEnBloque = 0;

        items.forEach(item => {
          const text = item.textContent.toLowerCase();
          if (text.includes(query)) {
            item.style.display = 'flex';
            coincidenciasEnBloque++;
          } else {
            item.style.display = 'none';
          }
        });

        bloque.style.display = (coincidenciasEnBloque > 0 || query === '') ? 'block' : 'none';
      });
    }

    document.querySelectorAll('input[name="hard_skills"]').forEach(el => {
      el.addEventListener('change', () => {
        const total = document.querySelectorAll('input[name="hard_skills"]:checked').length;
        document.getElementById('count-hard').textContent = total + ' seleccionadas';
      });
    });

    document.querySelectorAll('input[name="soft_skills"]').forEach(el => {
      el.addEventListener('change', () => {
        const total = document.querySelectorAll('input[name="soft_skills"]:checked').length;
        document.getElementById('count-soft').textContent = total + ' seleccionadas';
      });
    });

    async function procesarFormulario(e) {
      e.preventDefault();
      const contenedor = document.getElementById('respuesta');
      contenedor.innerHTML = '<p class="text-blue-950 text-center font-bold text-sm">Procesando respuestas y calculando coincidencia...</p>';
      contenedor.classList.remove('hidden');

      const formData = new FormData();
      formData.append('nombre', document.getElementById('nombre').value);
      formData.append('carrera', document.getElementById('carrera').value);

      document.querySelectorAll('input[name="hard_skills"]:checked').forEach(c => formData.append('hard_skills', c.value));
      document.querySelectorAll('input[name="soft_skills"]:checked').forEach(c => formData.append('soft_skills', c.value));

      const archivoCV = document.getElementById('archivo_cv').files[0];
      if (archivoCV) formData.append('archivo_cv', archivoCV);

      try {
        const res = await fetch('procesar-estudiante', { method: 'POST', body: formData });
        const data = await res.json();

        let htmlVacantes = data.resultados.map((r, i) => `
          <div class="bg-white p-4 rounded-lg border border-slate-200 shadow-sm space-y-3">
            <div class="flex justify-between items-start">
              <div>
                <span class="text-[10px] font-bold text-slate-400 uppercase">Opción #${i + 1}</span>
                <h3 class="font-bold text-slate-800 text-base">${r.titulo}</h3>
                <p class="text-xs text-slate-500">${r.empresa} - 📍 ${r.ubicacion}</p>
              </div>
              <div class="text-right">
                <span class="text-2xl font-black text-blue-950">${r.score_total}%</span>
                <p class="text-[10px] text-slate-400 uppercase font-bold">Match ATS</p>
              </div>
            </div>

            <div class="flex gap-4 text-xs bg-slate-100 p-2 rounded text-slate-700">
              <span>Hard Skills: <b>${r.score_hard}%</b></span>
              <span>Soft Skills: <b>${r.score_soft}%</b></span>
            </div>

            <!-- Evaluación Hard Skills -->
            <div class="text-xs space-y-1">
              <p><strong>Hard Skills Coincidentes:</strong> ${r.hard_matches.length ? r.hard_matches.map(m => `<span class="bg-emerald-100 text-emerald-800 px-2 py-0.5 rounded font-semibold mr-1">✓ ${m}</span>`).join('') : '<span class="text-slate-400">Sin coincidencias</span>'}</p>
              <p><strong>Brechas Faltantes (Hard):</strong> ${r.hard_gaps.length ? r.hard_gaps.map(g => `<span class="bg-rose-100 text-rose-800 px-2 py-0.5 rounded font-semibold mr-1">+ ${g}</span>`).join('') : '<span class="text-emerald-600 font-semibold">Cumple 100%</span>'}</p>
            </div>

            <!-- Evaluación Soft Skills -->
            <div class="text-xs space-y-1 pt-1 border-t border-slate-100">
              <p><strong>Soft Skills Coincidentes:</strong> ${r.soft_matches.length ? r.soft_matches.map(m => `<span class="bg-blue-100 text-blue-900 px-2 py-0.5 rounded font-semibold mr-1">✓ ${m}</span>`).join('') : '<span class="text-slate-400">Sin coincidencias</span>'}</p>
              <p><strong>Brechas Faltantes (Soft):</strong> ${r.soft_gaps.length ? r.soft_gaps.map(g => `<span class="bg-amber-100 text-amber-800 px-2 py-0.5 rounded font-semibold mr-1">+ ${g}</span>`).join('') : '<span class="text-blue-900 font-semibold">Cumple 100%</span>'}</p>
            </div>

            <div class="bg-slate-100 text-slate-800 text-xs p-2.5 rounded border-l-4 border-blue-950 font-medium mt-2">
              Ruta Sugerida de Formación: ${r.upskilling}
            </div>
          </div>
        `).join('');

        contenedor.innerHTML = `
          <div class="bg-blue-950 text-white p-4 rounded-lg space-y-2">
            <h2 class="text-lg font-bold">${data.estudiante}</h2>
            <p class="text-xs text-blue-300">Programa: ${data.carrera}</p>
          </div>
          <h3 class="text-xs font-bold text-slate-500 uppercase mt-4">Resultados de Evaluación (${data.resultados.length} vacantes analizadas):</h3>
          ${htmlVacantes}
        `;
      } catch (err) {
        contenedor.innerHTML = '<p class="text-rose-600 font-bold text-sm">Error al procesar la solicitud.</p>';
      }
    }
  </script>
</body>
</html>"""

    return html_template.replace("__OPCIONES_CARRERAS__", opciones_carreras)\
                        .replace("__TOTAL_HARD__", str(len(config.CATALOGO_HARD_SKILLS)))\
                        .replace("__BLOQUES_HARD__", bloques_hard_skills)\
                        .replace("__SOFT_CHECKBOXES__", soft_checkboxes)
