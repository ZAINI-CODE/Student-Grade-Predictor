// Configuration
const API_URL_MULTI = "http://127.0.0.1:5000/predict-multi";

// Max marks per component (for frontend validation)
const MAX_MARKS = {
  quiz: 15,
  midterm: 25,
  assignment: 10,
  final: 40,
  participation: 10,
};

// Subject names (BSc CS semester example)
const SUBJECT_NAMES = [
  "Programming Fundamentals",
  "Discrete Mathematics",
  "Data Structures & Algorithms",
  "Database Systems",
  "Computer Organization & Architecture",
];

document.addEventListener("DOMContentLoaded", () => {
  const form = document.getElementById("subjects-form");
  const tbody = document.getElementById("subjects-body");
  const statusEl = document.getElementById("status");
  const resetBtn = document.getElementById("reset-btn");
  const predictBtn = document.getElementById("predict-btn");

  const ruleCgpaEl = document.getElementById("rule-cgpa");
  const modelCgpaEl = document.getElementById("model-cgpa");
  const subjectsResultsEl = document.getElementById("subjects-results");

  // Build 5 subject rows
  for (let i = 0; i < 5; i++) {
    const row = document.createElement("tr");
    row.dataset.subjectIndex = String(i + 1);

    row.innerHTML = `
      <td class="subject-col">
        <div class="subject-label">${i + 1}. ${SUBJECT_NAMES[i] || "Subject " + (i + 1)}</div>
      </td>
      <td><input type="number" min="0" max="${MAX_MARKS.quiz}" step="1" placeholder="0" class="mark-input" data-field="quiz" /></td>
      <td><input type="number" min="0" max="${MAX_MARKS.midterm}" step="1" placeholder="0" class="mark-input" data-field="midterm" /></td>
      <td><input type="number" min="0" max="${MAX_MARKS.assignment}" step="1" placeholder="0" class="mark-input" data-field="assignment" /></td>
      <td><input type="number" min="0" max="${MAX_MARKS.final}" step="1" placeholder="0" class="mark-input" data-field="final" /></td>
      <td><input type="number" min="0" max="${MAX_MARKS.participation}" step="1" placeholder="0" class="mark-input" data-field="participation" /></td>
    `;

    tbody.appendChild(row);
  }

  // Add input animations
  const inputs = tbody.querySelectorAll("input");
  inputs.forEach((input) => {
    input.addEventListener("input", (e) => {
      if (e.target.value) {
        e.target.classList.remove("invalid");
      }
    });

    // Add ripple effect on focus
    input.addEventListener("focus", (e) => {
      const cell = e.target.parentElement;
      cell.style.transform = "scale(1.02)";
      cell.style.transition = "transform 0.2s ease";
    });

    input.addEventListener("blur", (e) => {
      const cell = e.target.parentElement;
      cell.style.transform = "scale(1)";
    });
  });

  // Helper: clear status
  function clearStatus() {
    statusEl.textContent = "";
    statusEl.className = "status";
  }

  // Helper: set status
  function setStatus(message, type = "info") {
    statusEl.textContent = message;
    let cls = "status";
    if (type === "error") cls += " error";
    else if (type === "success") cls += " success";
    else if (type === "info") cls += " info";
    statusEl.className = cls;
  }

  // Show loading state
  function showLoading() {
    predictBtn.classList.add("loading");
    predictBtn.disabled = true;
    predictBtn.innerHTML = `
      <span class="spinner"></span>
      Analyzing & Predicting...
      <span class="btn-shine"></span>
    `;
    setStatus("Processing your marks and calculating CGPA...", "info");
  }

  // Hide loading state
  function hideLoading() {
    predictBtn.classList.remove("loading");
    predictBtn.disabled = false;
    predictBtn.innerHTML = `
      <span class="btn-icon">✨</span>
      Predict Overall CGPA
      <span class="btn-shine"></span>
    `;
  }

  // Frontend validation for all subjects
  function collectAndValidateSubjects() {
    const rows = Array.from(tbody.querySelectorAll("tr"));
    const subjects = [];
    let firstError = null;

    // Clear previous invalid classes
    tbody.querySelectorAll("input").forEach((input) => {
      input.classList.remove("invalid");
    });

    rows.forEach((row, i) => {
      const index = i + 1;
      const inputs = Array.from(row.querySelectorAll("input.mark-input"));
      const subject = {};

      for (const input of inputs) {
        const field = input.dataset.field;
        const raw = input.value.trim();

        if (raw === "") {
          if (!firstError) {
            firstError = `Subject ${index}: All fields are required.`;
          }
          input.classList.add("invalid");
          continue;
        }

        const value = Number(raw);
        if (Number.isNaN(value)) {
          if (!firstError) {
            firstError = `Subject ${index}: '${field}' must be a number.`;
          }
          input.classList.add("invalid");
          continue;
        }

        const max = MAX_MARKS[field];
        if (value < 0 || value > max) {
          if (!firstError) {
            firstError = `Subject ${index}: '${field}' must be between 0 and ${max}.`;
          }
          input.classList.add("invalid");
          continue;
        }

        subject[field] = value;
      }

      subjects.push(subject);
    });

    if (firstError) {
      return { ok: false, error: firstError, subjects: [] };
    }

    return { ok: true, error: null, subjects };
  }

  // Animated number counter
  function animateValue(element, start, end, duration) {
    const range = end - start;
    const increment = range / (duration / 16);
    let current = start;

    const timer = setInterval(() => {
      current += increment;
      if ((increment > 0 && current >= end) || (increment < 0 && current <= end)) {
        element.textContent = end.toFixed(2);
        clearInterval(timer);
      } else {
        element.textContent = current.toFixed(2);
      }
    }, 16);
  }

  // Render results with animations
  function renderResults(data) {
    // Overall CGPA with animation
    const prevRuleCgpa = parseFloat(ruleCgpaEl.textContent) || 0;
    const prevModelCgpa = parseFloat(modelCgpaEl.textContent) || 0;

    if (data.rule_overall_cgpa != null) {
      animateValue(ruleCgpaEl, prevRuleCgpa, data.rule_overall_cgpa, 600);
    } else {
      ruleCgpaEl.textContent = "–";
    }

    if (data.model_overall_cgpa != null) {
      animateValue(modelCgpaEl, prevModelCgpa, data.model_overall_cgpa, 600);
    } else {
      modelCgpaEl.textContent = "–";
    }

    // Subject cards with stagger animation
    subjectsResultsEl.innerHTML = "";
    if (Array.isArray(data.subjects)) {
      data.subjects.forEach((sub, idx) => {
        const card = document.createElement("div");
        card.className = "subject-card";
        card.style.opacity = "0";
        card.style.transform = "translateY(20px)";

        const name = SUBJECT_NAMES[idx] || `Subject ${sub.subject_index}`;

        const total = typeof sub.total_marks === "number"
          ? sub.total_marks.toFixed(2)
          : sub.total_marks;

        card.innerHTML = `
          <div class="subject-card-header">
            <div class="subject-card-title">${sub.subject_index}. ${name}</div>
            <span class="subject-grade-pill">Grade: <strong>${sub.grade}</strong></span>
          </div>
          <div class="subject-metrics">
            <span class="subject-metrics-label">Total Marks:</span>
            <span>${total}</span>
          </div>
        `;

        subjectsResultsEl.appendChild(card);

        // Stagger animation
        setTimeout(() => {
          card.style.transition = "all 0.4s ease-out";
          card.style.opacity = "1";
          card.style.transform = "translateY(0)";
        }, idx * 100);
      });
    }
  }

  // Reset form with animation
  function resetForm() {
    // Fade out existing results
    const cards = subjectsResultsEl.querySelectorAll(".subject-card");
    cards.forEach((card, idx) => {
      setTimeout(() => {
        card.style.opacity = "0";
        card.style.transform = "translateY(-10px)";
      }, idx * 50);
    });

    setTimeout(() => {
      tbody.querySelectorAll("input").forEach((input) => {
        input.value = "";
        input.classList.remove("invalid");
      });
      ruleCgpaEl.textContent = "–";
      modelCgpaEl.textContent = "–";
      subjectsResultsEl.innerHTML = "";
      clearStatus();
    }, 300);
  }

  // Attach events
  resetBtn.addEventListener("click", (e) => {
    e.preventDefault();
    resetForm();
  });

  form.addEventListener("submit", async (e) => {
    e.preventDefault();
    clearStatus();

    const { ok, error, subjects } = collectAndValidateSubjects();
    if (!ok) {
      setStatus("❌ " + error, "error");
      return;
    }

    // Show loading spinner
    showLoading();

    try {
      const resp = await fetch(API_URL_MULTI, {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({ subjects }),
      });

      const data = await resp.json();

      if (!resp.ok) {
        const msg = data && data.error ? data.error : "Server error.";
        hideLoading();
        setStatus("❌ " + msg, "error");
        return;
      }

      // Simulate minimum loading time for better UX
      await new Promise((resolve) => setTimeout(resolve, 800));

      renderResults(data);
      hideLoading();
      setStatus("✅ Prediction complete! Your results are ready.", "success");
    } catch (err) {
      console.error(err);
      hideLoading();
      setStatus("⚠️ Failed to contact backend. Is it running on port 5000?", "error");
    }
  });
});dir