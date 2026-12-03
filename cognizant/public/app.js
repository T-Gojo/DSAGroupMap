let currentPath = '';

async function loadContent(path = '') {
  currentPath = path;
  const content = document.getElementById('content');
  content.innerHTML = '<div class="loading">Loading...</div>';
  
  try {
    const response = await fetch(`/api/browse?path=${encodeURIComponent(path)}`);
    const data = await response.json();
    
    updateBreadcrumb(path);
    
    if (data.type === 'directory') {
      renderDirectory(data.items);
    } else if (data.type === 'file') {
      renderMarkdown(data.content);
    }
  } catch (error) {
    content.innerHTML = '<div class="loading">Error loading content</div>';
  }
}

function updateBreadcrumb(path) {
  const breadcrumb = document.getElementById('breadcrumb');
  const parts = path ? path.split('/').filter(p => p) : [];
  
  let html = '<a href="#" onclick="loadContent(\'\'); return false;">🏠 Home</a>';
  let currentPath = '';
  
  parts.forEach((part, index) => {
    currentPath += (currentPath ? '/' : '') + part;
    const pathCopy = currentPath;
    html += ` <span>/</span> <a href="#" onclick="loadContent('${pathCopy}'); return false;">${part}</a>`;
  });
  
  breadcrumb.innerHTML = html;
}

function renderDirectory(items) {
  const content = document.getElementById('content');
  
  if (items.length === 0) {
    content.innerHTML = '<div class="loading">Empty directory</div>';
    return;
  }
  
  const directories = items.filter(item => item.isDirectory);
  const files = items.filter(item => !item.isDirectory);
  
  let html = '<ul class="file-list">';
  
  directories.forEach(item => {
    html += `
      <li class="file-item directory" onclick="loadContent('${item.path}')">
        <span class="icon">📁</span>
        <span>${item.name}</span>
      </li>
    `;
  });
  
  files.forEach(item => {
    html += `
      <li class="file-item file" onclick="loadContent('${item.path}')">
        <span class="icon">📄</span>
        <span>${item.name}</span>
      </li>
    `;
  });
  
  html += '</ul>';
  content.innerHTML = html;
}

function renderMarkdown(html) {
  const content = document.getElementById('content');
  content.innerHTML = `<div class="markdown-content">${html}</div>`;
}

// Load root directory on page load
loadContent('');
