document.addEventListener('DOMContentLoaded', () => {
    initAccordions();
    initQuizzes();
    initProgressBar();
    initThemeToggle();
    initSidebar();
});

function initAccordions() {
    const accordionHeaders = document.querySelectorAll('.accordion-header');
    
    accordionHeaders.forEach(header => {
        header.addEventListener('click', () => {
            const item = header.parentElement;
            const isActive = item.classList.contains('active');
            
            document.querySelectorAll('.accordion-item').forEach(i => {
                i.classList.remove('active');
            });
            
            if (!isActive) {
                item.classList.add('active');
            }
        });
    });
    
    const accordionToggle = document.querySelector('.accordion-toggle');
    if (accordionToggle) {
        accordionToggle.addEventListener('click', () => {
            const isExpanded = accordionToggle.dataset.expanded === 'true';
            const items = document.querySelectorAll('.accordion-item');
            
            if (isExpanded) {
                items.forEach(item => item.classList.remove('active'));
                accordionToggle.textContent = 'Mostrar todo';
                accordionToggle.dataset.expanded = 'false';
            } else {
                items.forEach(item => item.classList.add('active'));
                accordionToggle.textContent = 'Ocultar todo';
                accordionToggle.dataset.expanded = 'true';
            }
        });
    }
}

function initQuizzes() {
    const quizzes = document.querySelectorAll('.quiz');
    
    quizzes.forEach(quiz => {
        const questions = quiz.querySelectorAll('.quiz-question');
        
        questions.forEach(question => {
            const options = question.querySelectorAll('.quiz-option');
            const checkBtn = question.querySelector('.quiz-btn');
            const result = question.querySelector('.quiz-result');
            const correctAnswer = question.dataset.correct;
            
            options.forEach(option => {
                option.addEventListener('click', () => {
                    options.forEach(o => o.classList.remove('selected'));
                    option.classList.add('selected');
                });
            });
            
            if (checkBtn) {
                checkBtn.addEventListener('click', () => {
                    const selected = question.querySelector('.quiz-option.selected');
                    
                    if (!selected) {
                        return;
                    }
                    
                    const selectedValue = selected.dataset.value;
                    const isCorrect = selectedValue === correctAnswer;
                    
                    options.forEach(option => {
                        const optionValue = option.dataset.value;
                        option.classList.remove('selected');
                        
                        if (optionValue === correctAnswer) {
                            option.classList.add('correct');
                        } else if (optionValue === selectedValue && !isCorrect) {
                            option.classList.add('incorrect');
                        }
                        
                        option.style.pointerEvents = 'none';
                    });
                    
                    if (result) {
                        result.classList.add('show');
                        if (isCorrect) {
                            result.classList.add('success');
                            result.classList.remove('error');
                            result.innerHTML = '¡Correcto! Has respondido correctamente.';
                        } else {
                            result.classList.add('error');
                            result.classList.remove('success');
                            result.innerHTML = 'Incorrecto. La respuesta correcta es: ' + 
                                question.querySelector(`[data-value="${correctAnswer}"] .quiz-option-label`).textContent;
                        }
                    }
                    
                    if (checkBtn) {
                        checkBtn.style.display = 'none';
                    }
                });
            }
        });
    });
}

function initProgressBar() {
    const progressFill = document.querySelector('.progress-fill');
    const progressText = document.querySelector('.progress-text');
    
    if (!progressFill) return;
    
    const totalChapters = 15;
    let completedChapters = 0;
    
    const savedProgress = localStorage.getItem('courseProgress');
    if (savedProgress) {
        completedChapters = parseInt(savedProgress);
    }
    
    const currentChapter = getCurrentChapterNumber();
    if (currentChapter && currentChapter <= totalChapters) {
        completedChapters = Math.max(completedChapters, currentChapter - 1);
    }
    
    updateProgress(completedChapters, totalChapters);
    
    document.querySelectorAll('.chapter-item').forEach(item => {
        item.addEventListener('click', () => {
            const chapterNum = item.dataset.chapter;
            if (chapterNum) {
                const newProgress = parseInt(chapterNum);
                if (newProgress > completedChapters) {
                    completedChapters = newProgress;
                    localStorage.setItem('courseProgress', completedChapters);
                    updateProgress(completedChapters, totalChapters);
                }
            }
        });
    });
    
    const chapterNavLinks = document.querySelectorAll('.chapter-nav a');
    chapterNavLinks.forEach(link => {
        link.addEventListener('click', () => {
            const href = link.getAttribute('href');
            const match = href.match(/capitulo(\d+)\.html/);
            if (match) {
                const chapterNum = parseInt(match[1]);
                if (chapterNum > completedChapters) {
                    completedChapters = chapterNum;
                    localStorage.setItem('courseProgress', completedChapters);
                    updateProgress(completedChapters, totalChapters);
                }
            }
        });
    });
    
    function updateProgress(completed, total) {
        const percentage = (completed / total) * 100;
        progressFill.style.width = percentage + '%';
        
        if (progressText) {
            progressText.textContent = Math.round(percentage) + '% completado';
        }
    }
}

function getCurrentChapterNumber() {
    const path = window.location.pathname;
    const match = path.match(/capitulo(\d+)\.html/);
    return match ? parseInt(match[1]) : null;
}

function initThemeToggle() {
    const themeToggle = document.querySelector('.theme-toggle');
    
    if (!themeToggle) return;
    
    const savedTheme = localStorage.getItem('theme');
    if (savedTheme === 'light') {
        document.body.classList.add('light-mode');
        themeToggle.textContent = '☀️';
    }
    
    themeToggle.addEventListener('click', () => {
        const isLight = document.body.classList.toggle('light-mode');
        
        if (isLight) {
            localStorage.setItem('theme', 'light');
            themeToggle.textContent = '☀️';
        } else {
            localStorage.setItem('theme', 'dark');
            themeToggle.textContent = '🌙';
        }
    });
}

function initSidebar() {
    const mobileMenuBtn = document.querySelector('.mobile-menu-btn');
    const sidebar = document.querySelector('.sidebar');
    
    if (mobileMenuBtn && sidebar) {
        mobileMenuBtn.addEventListener('click', () => {
            sidebar.classList.toggle('active');
        });
    }
    
    const currentPage = window.location.pathname;
    const sidebarLinks = document.querySelectorAll('.sidebar-links a');
    
    sidebarLinks.forEach(link => {
        const href = link.getAttribute('href');
        if (currentPage.includes(href)) {
            link.classList.add('active');
        }
    });
}