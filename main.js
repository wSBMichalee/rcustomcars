
document.addEventListener('DOMContentLoaded', () => {

  const header = document.getElementById('site-header');

  const onScroll = () => {
    if (window.scrollY > 40) {
      header.classList.add('scrolled');
    } else {
      header.classList.remove('scrolled');
    }
  };
  window.addEventListener('scroll', onScroll, { passive: true });

  const hamburger = document.getElementById('hamburger');
  const mobileNav = document.getElementById('mobile-nav');

  hamburger?.addEventListener('click', () => {
    const isOpen = hamburger.classList.toggle('open');
    mobileNav.classList.toggle('open', isOpen);
    hamburger.setAttribute('aria-expanded', isOpen);
    mobileNav.setAttribute('aria-hidden', !isOpen);
  });

  // Close mobile nav on link click
  mobileNav?.querySelectorAll('a').forEach(link => {
    link.addEventListener('click', () => {
      hamburger.classList.remove('open');
      mobileNav.classList.remove('open');
      hamburger.setAttribute('aria-expanded', 'false');
      mobileNav.setAttribute('aria-hidden', 'true');
    });
  });

  document.querySelectorAll('a[href^="#"]').forEach(anchor => {
    anchor.addEventListener('click', e => {
      const id = anchor.getAttribute('href');
      if (id === '#') return;
      const target = document.querySelector(id);
      if (target) {
        e.preventDefault();
        const offset = 90; // header height
        const top = target.getBoundingClientRect().top + window.scrollY - offset;
        window.scrollTo({ top, behavior: 'smooth' });
      }
    });
  });

  const fadeEls = document.querySelectorAll('.fade-in');
  const observer = new IntersectionObserver(
    (entries) => {
      entries.forEach(entry => {
        if (entry.isIntersecting) {
          entry.target.classList.add('visible');
          observer.unobserve(entry.target);
        }
      });
    },
    { threshold: 0.12, rootMargin: '0px 0px -40px 0px' }
  );
  fadeEls.forEach(el => observer.observe(el));

  const filterBtns = document.querySelectorAll('.filter-btn');
  const projectItems = document.querySelectorAll('.project-item');

  filterBtns.forEach(btn => {
    btn.addEventListener('click', () => {
      // Update active state
      filterBtns.forEach(b => {
        b.classList.remove('active');
        b.setAttribute('aria-selected', 'false');
      });
      btn.classList.add('active');
      btn.setAttribute('aria-selected', 'true');

      const filter = btn.dataset.filter;

      projectItems.forEach(item => {
        const cat = item.dataset.cat;
        const show = filter === 'all' || cat === filter;

        item.style.transition = 'opacity 0.3s ease, transform 0.3s ease';

        if (show) {
          item.classList.remove('hidden');
          requestAnimationFrame(() => {
            item.style.opacity = '1';
            item.style.transform = '';
          });
        } else {
          item.style.opacity = '0';
          item.style.transform = 'scale(0.95)';
          setTimeout(() => item.classList.add('hidden'), 300);
        }
      });
    });
  });

  const track = document.getElementById('events-track');
  const prevBtn = document.getElementById('events-prev');
  const nextBtn = document.getElementById('events-next');

  if (track && prevBtn && nextBtn) {
    const cards = track.querySelectorAll('.event-card');
    const cardWidth = () => {
      if (cards.length === 0) return 344;
      const card = cards[0];
      return card.offsetWidth + 24; // width + gap
    };
    let current = 0;
    const maxSlide = () => Math.max(0, cards.length - getVisible());
    const getVisible = () => {
      const w = window.innerWidth;
      if (w < 600) return 1;
      if (w < 1000) return 2;
      return 3;
    };

    const updateSlider = () => {
      const maxIdx = maxSlide();
      current = Math.min(current, maxIdx);
      track.style.transform = `translateX(-${current * cardWidth()}px)`;
      prevBtn.style.opacity = current === 0 ? '0.3' : '1';
      nextBtn.style.opacity = current >= maxIdx ? '0.3' : '1';
    };

    prevBtn.addEventListener('click', () => {
      current = Math.max(0, current - 1);
      updateSlider();
    });

    nextBtn.addEventListener('click', () => {
      current = Math.min(maxSlide(), current + 1);
      updateSlider();
    });

    window.addEventListener('resize', updateSlider, { passive: true });
    updateSlider();
  }

  const form = document.getElementById('contact-form');
  const successMsg = document.getElementById('form-success');
  const submitBtn = document.getElementById('form-submit');

  form?.addEventListener('submit', e => {
    e.preventDefault();

    const name = document.getElementById('form-name');
    const email = document.getElementById('form-email');

    let valid = true;

    [name, email].forEach(field => {
      field.style.borderColor = '';
      if (!field.value.trim()) {
        field.style.borderColor = 'rgba(255,80,80,0.5)';
        valid = false;
      }
    });

    if (!valid) return;

    // Simulate send
    submitBtn.textContent = 'Wysyłanie...';
    submitBtn.disabled = true;

    setTimeout(() => {
      successMsg.hidden = false;
      form.reset();
      submitBtn.textContent = 'Wyślij zapytanie';
      submitBtn.disabled = false;

      setTimeout(() => { successMsg.hidden = true; }, 6000);
    }, 1200);
  });

  const heroCar = document.getElementById('hero-car-img');

  if (heroCar && window.matchMedia('(min-width: 768px)').matches) {
    document.addEventListener('mousemove', (e) => {
      const xPct = (e.clientX / window.innerWidth - 0.5) * 2;
      const yPct = (e.clientY / window.innerHeight - 0.5) * 2;
      const x = xPct * 6;
      const y = yPct * 4;
      heroCar.style.transform = `translate(${x}px, ${y}px)`;
    }, { passive: true });
  }

  const sections = document.querySelectorAll('section[id]');
  const navLinks = document.querySelectorAll('.nav-link');

  const spyObserver = new IntersectionObserver(
    (entries) => {
      entries.forEach(entry => {
        if (entry.isIntersecting) {
          const id = entry.target.id;
          navLinks.forEach(link => {
            link.classList.toggle('active-nav', link.getAttribute('href') === `#${id}`);
          });
        }
      });
    },
    { rootMargin: '-40% 0px -50% 0px' }
  );
  sections.forEach(s => spyObserver.observe(s));

  class GridWave {
    constructor(canvas) {
      this.canvas = canvas;
      this.ctx = canvas.getContext('2d');
      this.points = [];
      this.mouse = { x: -1000, y: -1000 };
      this.cellSize = 40; // Size of each grid square
      this.dotSize = 1.5;   // Base dot size (very subtle)
      this.maxGlow = 180;  // Radius of the wave effect
      
      this.init();
      window.addEventListener('resize', () => this.resize());
      
      // Listen for mouse move on the parent container
      const parent = canvas.parentElement;
      parent.addEventListener('mousemove', e => {
        const rect = parent.getBoundingClientRect();
        this.mouse.x = e.clientX - rect.left;
        this.mouse.y = e.clientY - rect.top;
      }, { passive: true });

      parent.addEventListener('mouseleave', () => {
        this.mouse.x = -1000;
        this.mouse.y = -1000;
      }, { passive: true });

      this.animate();
    }

    init() {
      this.resize();
    }

    resize() {
      const parent = this.canvas.parentElement;
      this.canvas.width = parent.offsetWidth;
      this.canvas.height = parent.offsetHeight;
      
      this.cols = Math.ceil(this.canvas.width / this.cellSize) + 1;
      this.rows = Math.ceil(this.canvas.height / this.cellSize) + 1;
    }

    draw() {
      this.ctx.clearRect(0, 0, this.canvas.width, this.canvas.height);
      
      for (let i = 0; i < this.cols; i++) {
        for (let j = 0; j < this.rows; j++) {
          const x = i * this.cellSize;
          const y = j * this.cellSize;
          
          const dx = this.mouse.x - x;
          const dy = this.mouse.y - y;
          const dist = Math.sqrt(dx * dx + dy * dy);
          
          // Easing for the wave/glow effect
          let opacity = 0.03; // Base subtle visibility
          let scale = 1;
          
          if (dist < this.maxGlow) {
            const factor = 1 - dist / this.maxGlow;
            opacity = 0.03 + (factor * 0.4); // Max 43% opacity
            scale = 1 + (factor * 1.5);    // Grow slightly
          }
          
          // Draw a small subtle "square" or "dot" at intersections
          this.ctx.fillStyle = `rgba(255, 255, 255, ${opacity})`;
          this.ctx.fillRect(
            x - (this.dotSize * scale) / 2, 
            y - (this.dotSize * scale) / 2, 
            this.dotSize * scale, 
            this.dotSize * scale
          );
          
          // Draw subtle grid lines connecting them IF they are near mouse
          if (dist < this.maxGlow * 1.2) {
             const lineOpacity = (1 - dist / (this.maxGlow * 1.2)) * 0.08;
             this.ctx.strokeStyle = `rgba(255, 255, 255, ${lineOpacity})`;
             this.ctx.lineWidth = 0.5;
             
             // Vertical line fragment
             this.ctx.beginPath();
             this.ctx.moveTo(x, y - 10);
             this.ctx.lineTo(x, y + 10);
             this.ctx.stroke();
             
             // Horizontal line fragment
             this.ctx.beginPath();
             this.ctx.moveTo(x - 10, y);
             this.ctx.lineTo(x + 10, y);
             this.ctx.stroke();
          }
        }
      }
    }

    animate() {
      this.draw();
      requestAnimationFrame(() => this.animate());
    }
  }

  // Initialize for all canvases
  document.querySelectorAll('.grid-canvas').forEach(canvas => new GridWave(canvas));

  const reelsTrack = document.getElementById('reels-track');
  const reelsPrev = document.getElementById('reels-prev');
  const reelsNext = document.getElementById('reels-next');

  if (reelsTrack && reelsPrev && reelsNext) {
    const cards = reelsTrack.querySelectorAll('.reel-card');
    let current = 0;

    const getVisibleCount = () => {
      const w = window.innerWidth;
      if (w < 600) return 1.2;
      if (w < 800) return 2;
      if (w < 1200) return 3;
      return 4;
    };

    const updateReels = () => {
      const visible = getVisibleCount();
      const maxIdx = Math.max(0, cards.length - Math.floor(visible));
      current = Math.min(current, maxIdx);
      
      const cardWidth = cards[0].offsetWidth + 24; // width + gap
      reelsTrack.style.transform = `translateX(-${current * cardWidth}px)`;

      reelsPrev.style.opacity = current === 0 ? '0.3' : '1';
      reelsPrev.style.pointerEvents = current === 0 ? 'none' : 'auto';
      reelsNext.style.opacity = current >= maxIdx ? '0.3' : '1';
      reelsNext.style.pointerEvents = current >= maxIdx ? 'none' : 'auto';
    };

    reelsPrev.addEventListener('click', () => {
      current = Math.max(0, current - 1);
      updateReels();
    });

    reelsNext.addEventListener('click', () => {
      const visible = getVisibleCount();
      const maxIdx = Math.max(0, cards.length - Math.floor(visible));
      current = Math.min(maxIdx, current + 1);
      updateReels();
    });

    window.addEventListener('resize', updateReels, { passive: true });
    updateReels();
    setTimeout(updateReels, 500); // Buffer for layout
  }

  const reelCards = document.querySelectorAll('.reel-card');
  reelCards.forEach(card => {
    const video = card.querySelector('video');
    if (!video) return;

    card.addEventListener('mouseenter', () => {
      video.play().catch(() => { /* Autoplay blocked */ });
    });

    card.addEventListener('mouseleave', () => {
      video.pause();
    });
  });

  const lightbox = document.getElementById('lightbox');
  const lightboxImg = document.getElementById('lightbox-img');
  const lightboxTitle = document.getElementById('lightbox-title');
  const lightboxCat = document.getElementById('lightbox-category');
  const lightboxClose = document.getElementById('lightbox-close');
  // projectItems is already declared near line 80

  projectItems.forEach(item => {
    item.addEventListener('click', () => {
      const img = item.querySelector('.project-img');
      const title = item.getAttribute('data-title') || 'Projekt Mercedes';
      const cat = item.querySelector('.project-cat')?.textContent || item.getAttribute('data-cat') || 'Bodykit';
      
      if (!img) return;

      lightboxImg.src = img.src;
      lightboxTitle.textContent = title;
      lightboxCat.textContent = cat;
      
      lightbox.classList.add('active');
      lightbox.setAttribute('aria-hidden', 'false');
      document.body.style.overflow = 'hidden'; // Lock scroll
    });
  });

  const closeLightbox = () => {
    if (!lightbox) return;
    lightbox.classList.remove('active');
    lightbox.setAttribute('aria-hidden', 'true');
    document.body.style.overflow = ''; // Unlock scroll
  };

  if (lightboxClose) lightboxClose.addEventListener('click', closeLightbox);
  
  if (lightbox) {
    lightbox.addEventListener('click', (e) => {
      if (e.target === lightbox) closeLightbox();
    });
  }

  document.addEventListener('keydown', (e) => {
    if (e.key === 'Escape' && lightbox && lightbox.classList.contains('active')) {
      closeLightbox();
    }
  });

});
