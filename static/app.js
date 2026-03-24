// 统一 API 调用
async function api(method, path, body) {
  const opts = { method, headers: {} };
  if (body instanceof FormData) {
    opts.body = body;
  } else if (body) {
    opts.headers['Content-Type'] = 'application/json';
    opts.body = JSON.stringify(body);
  }
  const res = await fetch(path, opts);
  return res.json();
}

// 显示错误
function showError(el, msg) {
  el.innerHTML = `<div class="error-msg">⚠️ ${msg}</div>`;
}

// 显示加载
function showLoading(el, text = '处理中...') {
  el.innerHTML = `<div class="result-placeholder"><div class="spinner"></div><span>${text}</span></div>`;
}

// 下载图片
async function downloadImage(url, filename) {
  const a = document.createElement('a');
  a.href = url;
  a.download = filename || 'image.png';
  document.body.appendChild(a);
  a.click();
  document.body.removeChild(a);
}
