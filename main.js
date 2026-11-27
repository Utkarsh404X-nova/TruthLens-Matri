const input = document.getElementById('fileInput');
const dropzone = document.getElementById('dropzone');
const selected = document.getElementById('selectedFile');
const form = document.getElementById('uploadForm');
if (input) {
  input.addEventListener('change', () => {
    selected.textContent = input.files.length ? `Selected: ${input.files[0].name}` : 'No file selected';
  });
  ['dragenter','dragover'].forEach(evt => dropzone.addEventListener(evt, e => {
    e.preventDefault(); dropzone.classList.add('dragover');
  }));
  ['dragleave','drop'].forEach(evt => dropzone.addEventListener(evt, e => {
    e.preventDefault(); dropzone.classList.remove('dragover');
  }));
  dropzone.addEventListener('drop', e => {
    if (e.dataTransfer.files.length) {
      input.files = e.dataTransfer.files;
      selected.textContent = `Selected: ${input.files[0].name}`;
    }
  });
  form.addEventListener('submit', () => {
    const btn = document.getElementById('analyzeBtn');
    btn.innerHTML = 'ANALYSING FILE <span>◌</span>';
    btn.disabled = true;
  });
}
