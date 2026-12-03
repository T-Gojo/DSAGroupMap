const express = require('express');
const fs = require('fs');
const path = require('path');
const { marked } = require('marked');

const app = express();
const PORT = 3000;

app.use(express.static('public'));

// API endpoint to list directory contents
app.get('/api/browse', (req, res) => {
  const requestedPath = req.query.path || '';
  const fullPath = path.join(__dirname, requestedPath);
  
  try {
    const stats = fs.statSync(fullPath);
    
    if (stats.isFile() && fullPath.endsWith('.md')) {
      const content = fs.readFileSync(fullPath, 'utf-8');
      const html = marked(content);
      res.json({ type: 'file', content: html, path: requestedPath });
    } else if (stats.isDirectory()) {
      const items = fs.readdirSync(fullPath);
      const fileList = items
        .filter(item => !item.startsWith('.'))
        .map(item => {
          const itemPath = path.join(fullPath, item);
          const itemStats = fs.statSync(itemPath);
          return {
            name: item,
            path: path.join(requestedPath, item),
            isDirectory: itemStats.isDirectory(),
            isMarkdown: item.endsWith('.md')
          };
        }).filter(item => item.isDirectory || item.isMarkdown);
      
      res.json({ type: 'directory', items: fileList, path: requestedPath });
    } else {
      res.status(400).json({ error: 'Not a markdown file or directory' });
    }
  } catch (error) {
    res.status(404).json({ error: 'Path not found' });
  }
});

app.listen(PORT, () => {
  console.log(`Markdown viewer running at http://localhost:${PORT}`);
  console.log('Opening browser...');
  
  const open = process.platform === 'darwin' ? 'open' : 
               process.platform === 'win32' ? 'start' : 'xdg-open';
  require('child_process').exec(`${open} http://localhost:${PORT}`);
});
