// ==================== PAGE TRANSITIONS ====================

function enterAgent() {
  const landingPage = document.getElementById('landing-page');
  const agentInterface = document.getElementById('agent-interface');
  
  // Fade out landing page
  landingPage.style.transition = 'opacity 0.5s ease-out';
  landingPage.style.opacity = '0';
  
  setTimeout(() => {
    landingPage.style.display = 'none';
    agentInterface.style.display = 'block';
    agentInterface.style.opacity = '0';
    
    // Fade in agent interface
    setTimeout(() => {
      agentInterface.style.transition = 'opacity 0.5s ease-in';
      agentInterface.style.opacity = '1';
    }, 50);
  }, 500);
}

function exitAgent() {
  const landingPage = document.getElementById('landing-page');
  const agentInterface = document.getElementById('agent-interface');
  
  // Fade out agent interface
  agentInterface.style.transition = 'opacity 0.5s ease-out';
  agentInterface.style.opacity = '0';
  
  setTimeout(() => {
    agentInterface.style.display = 'none';
    landingPage.style.display = 'block';
    landingPage.style.opacity = '0';
    
    // Fade in landing page
    setTimeout(() => {
      landingPage.style.transition = 'opacity 0.5s ease-in';
      landingPage.style.opacity = '1';
    }, 50);
  }, 500);
}

// ==================== AGENT FUNCTIONALITY ====================

let startTime;

async function runAgent() {
  const input = document.getElementById("input").value;
  const output = document.getElementById("output");
  const statusDiv = document.getElementById("status");
  const statusText = statusDiv.querySelector(".status-text");
  const statusPulse = statusDiv.querySelector(".status-pulse");
  const validationBadge = document.getElementById("validation-badge");
  const mode = document.getElementById("mode").value;

  if (!input.trim()) {
    updateStatus("INPUT REQUIRED", "#ef4444", statusText, statusPulse);
    validationBadge.innerHTML = '<i class="fa-solid fa-circle-exclamation"></i><span>Input required</span>';
    validationBadge.style.background = 'rgba(239, 68, 68, 0.1)';
    validationBadge.style.borderColor = 'rgba(239, 68, 68, 0.3)';
    validationBadge.style.color = '#ef4444';
    return;
  }

  // Loading State
  startTime = Date.now();
  output.innerHTML = "<code>// ⚡ Processing your request...\n// 🤖 AI Agent is analyzing...\n// 🚀 Generating code...</code>";
  updateStatus("AI PROCESSING...", "#f59e0b", statusText, statusPulse);
  validationBadge.innerHTML = '<i class="fa-solid fa-spinner fa-spin"></i><span>Generating...</span>';
  validationBadge.style.background = 'rgba(245, 158, 11, 0.1)';
  validationBadge.style.borderColor = 'rgba(245, 158, 11, 0.3)';
  validationBadge.style.color = '#f59e0b';

  let finalInput = input;

  if (mode === "generate") {
    finalInput = "Generate production-ready code:\n" + input;
  } else if (mode === "fix") {
    finalInput = "Fix all bugs in the following code:\n" + input;
  }

  try {
    const res = await fetch("http://localhost:8000/run", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ input: finalInput })
    });

    const data = await res.json();
    const responseTime = ((Date.now() - startTime) / 1000).toFixed(2);

    output.innerHTML = "<code>" + (data.output || "// No output generated") + "</code>";
    
    // Update stats
    updateStats(responseTime, data.output);
    
    // Success/Fail State
    if(data.validation === "PASS") {
        updateStatus("VALIDATION PASSED", "#22c55e", statusText, statusPulse);
        validationBadge.innerHTML = '<i class="fa-solid fa-circle-check"></i><span>Validation passed</span>';
        validationBadge.style.background = 'rgba(34, 197, 94, 0.1)';
        validationBadge.style.borderColor = 'rgba(34, 197, 94, 0.3)';
        validationBadge.style.color = '#22c55e';
    } else if (data.validation === "FAIL") {
        updateStatus("VALIDATION FAILED", "#ef4444", statusText, statusPulse);
        validationBadge.innerHTML = '<i class="fa-solid fa-circle-xmark"></i><span>Validation failed</span>';
        validationBadge.style.background = 'rgba(239, 68, 68, 0.1)';
        validationBadge.style.borderColor = 'rgba(239, 68, 68, 0.3)';
        validationBadge.style.color = '#ef4444';
    } else {
        updateStatus("TASK COMPLETE", "#3b82f6", statusText, statusPulse);
        validationBadge.innerHTML = '<i class="fa-solid fa-circle-check"></i><span>Task complete</span>';
        validationBadge.style.background = 'rgba(59, 130, 246, 0.1)';
        validationBadge.style.borderColor = 'rgba(59, 130, 246, 0.3)';
        validationBadge.style.color = '#3b82f6';
    }

  } catch (err) {
    const responseTime = ((Date.now() - startTime) / 1000).toFixed(2);
    output.innerHTML = "<code>// ❌ ERROR: Backend unreachable\n// Please make sure your backend server is running on http://localhost:8000\n\n// Connection failed after " + responseTime + "s</code>";
    updateStatus("SYSTEM OFFLINE", "#ef4444", statusText, statusPulse);
    validationBadge.innerHTML = '<i class="fa-solid fa-triangle-exclamation"></i><span>Backend offline</span>';
    validationBadge.style.background = 'rgba(239, 68, 68, 0.1)';
    validationBadge.style.borderColor = 'rgba(239, 68, 68, 0.3)';
    validationBadge.style.color = '#ef4444';
    
    document.getElementById('response-time').textContent = responseTime + 's';
  }
}

function updateStatus(text, color, textElement, pulseElement) {
  textElement.textContent = text;
  pulseElement.style.background = color;
  pulseElement.style.boxShadow = `0 0 15px ${color}`;
}

function updateStats(responseTime, code) {
  // Update response time
  document.getElementById('response-time').textContent = responseTime + 's';
  
  // Count lines
  const lines = code ? code.split('\n').length : 0;
  document.getElementById('lines-generated').textContent = lines;
  document.getElementById('line-count').textContent = lines + ' lines';
  
  // Detect file type
  let fileType = 'Unknown';
  if (code) {
    if (code.includes('class') && code.includes('Widget')) {
      fileType = 'Flutter/Dart';
    } else if (code.includes('import React') || code.includes('const') && code.includes('=>')) {
      fileType = 'React Native';
    } else if (code.includes('fun ') || code.includes('class') && code.includes('kotlin')) {
      fileType = 'Kotlin';
    } else if (code.includes('func ') || code.includes('var') && code.includes('swift')) {
      fileType = 'Swift';
    } else {
      fileType = 'Code';
    }
  }
  document.getElementById('file-type').textContent = fileType;
}

// ==================== UTILITY FUNCTIONS ====================

function copyOutput() {
  const output = document.getElementById("output");
  const text = output.textContent;
  
  navigator.clipboard.writeText(text).then(() => {
    // Visual feedback
    const btn = event.currentTarget;
    const originalHTML = btn.innerHTML;
    btn.innerHTML = '<i class="fa-solid fa-check"></i>';
    btn.style.color = '#22c55e';
    
    setTimeout(() => {
      btn.innerHTML = originalHTML;
      btn.style.color = '';
    }, 2000);
  }).catch(err => {
    console.error('Failed to copy:', err);
  });
}

function downloadCode() {
  const output = document.getElementById("output");
  const text = output.textContent;
  
  // Determine file extension based on content
  let extension = '.txt';
  if (text.includes('class') && text.includes('Widget')) {
    extension = '.dart';
  } else if (text.includes('import React')) {
    extension = '.jsx';
  } else if (text.includes('fun ') || text.includes('kotlin')) {
    extension = '.kt';
  } else if (text.includes('func ') || text.includes('swift')) {
    extension = '.swift';
  }
  
  const blob = new Blob([text], { type: 'text/plain' });
  const url = URL.createObjectURL(blob);
  const a = document.createElement('a');
  a.href = url;
  a.download = 'generated_code' + extension;
  document.body.appendChild(a);
  a.click();
  document.body.removeChild(a);
  URL.revokeObjectURL(url);
}

function pasteCode() {
  navigator.clipboard.readText().then(text => {
    document.getElementById('input').value = text;
  }).catch(err => {
    console.error('Failed to paste:', err);
  });
}

function clearInput() {
  document.getElementById('input').value = '';
}

function clearAll() {
  document.getElementById('input').value = '';
  document.getElementById('output').innerHTML = '<code>// Your AI-generated code will appear here...\n\n// MobileDevPro is ready to help you build amazing mobile apps!</code>';
  
  const statusDiv = document.getElementById("status");
  const statusText = statusDiv.querySelector(".status-text");
  const statusPulse = statusDiv.querySelector(".status-pulse");
  
  updateStatus("SYSTEM READY", "#22c55e", statusText, statusPulse);
  
  const validationBadge = document.getElementById("validation-badge");
  validationBadge.innerHTML = '<i class="fa-solid fa-circle-check"></i><span>Ready to generate</span>';
  validationBadge.style.background = 'rgba(0, 255, 245, 0.1)';
  validationBadge.style.borderColor = 'rgba(0, 255, 245, 0.3)';
  validationBadge.style.color = '#00fff5';
  
  // Reset stats
  document.getElementById('response-time').textContent = '--';
  document.getElementById('lines-generated').textContent = '--';
  document.getElementById('file-type').textContent = '--';
  document.getElementById('line-count').textContent = '-- lines';
}

// ==================== KEYBOARD SHORTCUTS ====================

document.addEventListener('DOMContentLoaded', function() {
  const input = document.getElementById('input');
  
  if (input) {
    input.addEventListener('keydown', function(e) {
      // Ctrl/Cmd + Enter to run agent
      if ((e.ctrlKey || e.metaKey) && e.key === 'Enter') {
        e.preventDefault();
        runAgent();
      }
    });
  }
  
  // Global keyboard shortcuts
  document.addEventListener('keydown', function(e) {
    // Escape to exit agent interface
    if (e.key === 'Escape') {
      const agentInterface = document.getElementById('agent-interface');
      if (agentInterface && agentInterface.style.display !== 'none') {
        exitAgent();
      }
    }
  });
});

// ==================== SMOOTH SCROLLING ====================

document.querySelectorAll('a[href^="#"]').forEach(anchor => {
  anchor.addEventListener('click', function (e) {
    e.preventDefault();
    const target = document.querySelector(this.getAttribute('href'));
    if (target) {
      target.scrollIntoView({
        behavior: 'smooth',
        block: 'start'
      });
    }
  });
});

// ==================== ANIMATIONS ON SCROLL ====================

const observerOptions = {
  threshold: 0.1,
  rootMargin: '0px 0px -50px 0px'
};

const observer = new IntersectionObserver((entries) => {
  entries.forEach(entry => {
    if (entry.isIntersecting) {
      entry.target.style.opacity = '1';
      entry.target.style.transform = 'translateY(0)';
    }
  });
}, observerOptions);

// Observe elements with data-aos attribute
document.addEventListener('DOMContentLoaded', () => {
  const elements = document.querySelectorAll('[data-aos]');
  elements.forEach(el => {
    el.style.opacity = '0';
    el.style.transform = 'translateY(30px)';
    el.style.transition = 'opacity 0.6s ease-out, transform 0.6s ease-out';
    observer.observe(el);
  });
});

console.log('%c🚀 MobileDevPro Agent Initialized', 'color: #00fff5; font-size: 16px; font-weight: bold;');
console.log('%c⚡ Press Ctrl+Enter in the input field to generate code', 'color: #ff00ff; font-size: 12px;');
console.log('%c🔧 Press Escape to exit the agent interface', 'color: #00d9ff; font-size: 12px;');