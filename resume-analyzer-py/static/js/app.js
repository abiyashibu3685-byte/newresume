// ==================== RESUME ANALYZER APP (PYTHON) ====================

const $ = id => document.getElementById(id);

let selectedFile = null;

document.addEventListener('DOMContentLoaded', () => {
    setupFileHandling();
    setupTabs();
});

function setupFileHandling() {
    const fileInput = $('file-input');
    const dropZone = $('drop-zone');

    fileInput.addEventListener('change', e => {
        selectedFile = e.target.files[0];
        if (selectedFile) updateStatus(`File: ${selectedFile.name}`);
    });

    dropZone.addEventListener('click', () => fileInput.click());
}

function updateStatus(text) {
    $('drop-zone-label').innerHTML = `<span class="drop-icon">📄</span><h3>${text}</h3>`;
}

async function analyzeResume() {
    const resumeText = $('resume-textarea').value.trim();
    const jdText = $('jd-textarea').value.trim();
    const selectedRole = $('job-role-select').value;

    if (!resumeText && !selectedFile) {
        showToast("Please provide a resume text or file", "error");
        return;
    }

    const formData = new FormData();
    if (selectedFile) formData.append('resume_file', selectedFile);
    formData.append('resume_text', resumeText);
    formData.append('jd_text', jdText);
    formData.append('selected_role', selectedRole);

    $('loading-indicator').style.display = 'block';
    $('results-section').style.display = 'none';

    try {
        const response = await fetch('/analyze', {
            method: 'POST',
            body: formData
        });

        const data = await response.json();
        if (data.error) {
            showToast(data.error, "error");
        } else {
            renderResults(data);
            showToast("Analysis Complete!", "success");
        }
    } catch (err) {
        showToast("Server error occurred", "error");
        console.error(err);
    } finally {
        $('loading-indicator').style.display = 'none';
    }
}

function renderResults(data) {
    const { resumeData, analysis } = data;
    $('results-section').style.display = 'block';

    // Score
    const score = analysis.matchScore;
    $('score-value').textContent = `${score}%`;
    const ring = $('score-ring-fill');
    const circumference = 2 * Math.PI * 54;
    ring.style.strokeDasharray = circumference;
    ring.style.strokeDashoffset = circumference - (score / 100) * circumference;

    // Stats
    $('stat-total-skills').textContent = resumeData.skills.length;
    $('stat-matched').textContent = analysis.matchedSkills.length;
    $('stat-missing').textContent = analysis.missingSkills.length;
    $('stat-years').textContent = resumeData.yearsOfExperience ? `${resumeData.yearsOfExperience} yrs` : 'N/A';

    // Tabs
    renderSkills(resumeData.skills, analysis);
    renderGap(analysis);
    renderRecs(analysis.recommendations);
    renderExperience(resumeData.experience);
}

function renderSkills(skills, analysis) {
    const container = $('skills-container');
    container.innerHTML = '<h3>Detected Skills</h3><div class="skills-grid"></div>';
    const grid = container.querySelector('.skills-grid');
    skills.forEach(s => {
        const isMatched = analysis.matchedSkills.includes(s);
        const badge = document.createElement('span');
        badge.className = `skill-badge ${isMatched ? 'matched' : 'extra'}`;
        badge.textContent = s;
        grid.appendChild(badge);
    });
}

function renderGap(analysis) {
    const container = $('gap-container');
    container.innerHTML = `
        <div class="mb-6">
            <div class="section-label">✅ Matched</div>
            <div class="skills-grid">${analysis.matchedSkills.map(s => `<span class="skill-badge matched">${s}</span>`).join('')}</div>
        </div>
        <div class="mb-6">
            <div class="section-label">❌ Missing</div>
            <div class="skills-grid">${analysis.missingSkills.map(s => `<span class="skill-badge missing">${s}</span>`).join('')}</div>
        </div>
    `;
}

function renderRecs(recs) {
    const container = $('rec-container');
    container.innerHTML = '<h3>Recommendations</h3><div class="rec-list"></div>';
    const list = container.querySelector('.rec-list');
    recs.forEach(r => {
        const item = document.createElement('div');
        item.className = 'rec-card';
        item.innerHTML = `
            <div class="rec-rank ${r.priority}">!</div>
            <div class="rec-content">
                <h4>${r.skill}</h4>
                <p>${r.action}</p>
            </div>
        `;
        list.appendChild(item);
    });
}

function renderExperience(exp) {
    const container = $('experience-container');
    if (!exp.length) {
        container.innerHTML = "<p>No experience detected</p>";
        return;
    }
    container.innerHTML = '<div class="timeline"></div>';
    const timeline = container.querySelector('.timeline');
    exp.forEach(e => {
        const item = document.createElement('div');
        item.className = 'timeline-item';
        item.innerHTML = `<h4>${e.title}</h4><div class="duration">${e.duration}</div><div class="company">${e.company}</div>`;
        timeline.appendChild(item);
    });
}

function setupTabs() {
    document.querySelectorAll('.tab').forEach(t => {
        t.addEventListener('click', () => {
            document.querySelectorAll('.tab').forEach(b => b.classList.remove('active'));
            document.querySelectorAll('.tab-content').forEach(c => c.classList.remove('active'));
            t.classList.add('active');
            $(t.dataset.tab).classList.add('active');
        });
    });
}

function showToast(msg, type) {
    const t = document.createElement('div');
    t.className = `toast ${type}`;
    t.textContent = msg;
    $('toast-container').appendChild(t);
    setTimeout(() => t.remove(), 3000);
}

function clearAll() {
    location.reload();
}
