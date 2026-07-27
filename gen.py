import re

with open('C:/Users/dell/.gemini/antigravity/scratch/yalamarthy-portfolio/isha.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Extract CSS
css_match = re.search(r'<style>(.*?)</style>', content, re.DOTALL)
css = css_match.group(1) if css_match else ''

html_template = f'''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>KitchenOS Case Study</title>
  <link href="https://api.fontshare.com/v2/css?f[]=satoshi@700,500,400&display=swap" rel="stylesheet" />
  <style>
{css}
  </style>
</head>
<body>

  <!-- Mobile hamburger -->
  <button class="hamburger" id="hamburger" aria-label="Open menu">
    <span></span><span></span><span></span>
  </button>
  <div class="nav-overlay" id="navOverlay"></div>

  <!-- SIDEBAR -->
  <nav class="sidebar" id="sidebar">
    <div class="sidebar-logo">Case Study</div>
    <span class="nav-label">Sections</span>

    <a class="nav-link active" href="#problem">
      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
        <circle cx="12" cy="12" r="10"/><line x1="12" y1="8" x2="12" y2="12"/><line x1="12" y1="16" x2="12.01" y2="16"/>
      </svg>
      Problem
    </a>

    <a class="nav-link" href="#solution-video">
      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
        <polygon points="5 3 19 12 5 21 5 3"/>
      </svg>
      Solution Video
    </a>

    <a class="nav-link" href="#user-journey">
      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
        <path d="M17 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/>
      </svg>
      Staff Journey
    </a>
  </nav>

  <!-- MAIN -->
  <main class="main">
    <div class="page">

      <!-- HERO / PROBLEM -->
      <section class="hero" id="problem">
        <h1>
          <span>How can one order manager handle lunch rush</span>
          <span>without losing speed, accuracy, or customer trust?</span>
        </h1>

        <p>
          <strong>Problem:</strong> During lunch rush, an Order Manager has to handle incoming orders, rider coordination, kitchen workload, batch decisions, inventory shortages, and customer calls simultaneously. Manual management leads to delays and frustrated customers.
        </p>

        <p>
          <strong>Solution:</strong> I designed KitchenOS to help operational staff manage these situations with confidence, faster decisions, and fewer operational delays.
        </p>

        <p class="label">Timeline: <span>6 Days</span></p>
      </section>

      <div class="section-gap"></div>

      <!-- SOLUTION VIDEO -->
      <section class="video-section" id="solution-video">
        <h2 class="video-section-title">Watch the Solution Walkthrough</h2>

        <div class="yt-player" id="ytPlayer">
          <div class="yt-video-wrap" id="ytWrap" style="display:flex; align-items:center; justify-content:center; flex-direction:column; background:#1a1a18;">
             <span style="color:#f0ece4; font-weight: 600; font-size: 1.4rem; margin-bottom: 12px; letter-spacing: 0.1em; text-transform: uppercase;">[ Video Placeholder ]</span>
             <p style="color:#9e9a92; font-size: 1rem;">(I will upload my own walkthrough video later.)</p>
          </div>
        </div>
      </section>

      <div class="section-gap"></div>

      <!-- USER JOURNEY -->
      <section id="user-journey" class="journey-section">
        <div class="journey-card">

          <div class="journey-title-box">
            <h2 class="journey-title">Let's Look at Ravi's Lunch Rush</h2>
          </div>

          <div class="journey-block">
            <p class="journey-body">It's <strong>12:45 PM</strong>. Lunch rush has already started. Orders are pouring in from <strong>Swiggy, Zomato, and Direct Orders</strong>.</p>
          </div>

          <div class="journey-block">
            <p class="journey-body">Ravi logs into KitchenOS and prepares for one of the busiest hours of the day. He feels <strong>focused</strong>, but he knows even a small mistake could delay multiple customer orders.</p>
          </div>

          <div class="journey-block">
            <p class="journey-body"><strong>"Let me stay ahead before everything gets busy."</strong> he thinks.</p>
          </div>

          <div class="journey-video-wrap">
            <div style="width:100%; aspect-ratio:16/10; background:#1a1a18; display:flex; align-items:center; justify-content:center; border:1px dashed rgba(200,169,110,0.3); border-radius:10px; color:#9e9a92;">
                *(Screenshot: Login Screen)*
            </div>
          </div>
          <p class="journey-caption">He logs into the dashboard.</p>

          <div class="journey-connector"></div>

          <div class="journey-block">
            <p class="journey-body">Now Ravi enters the dashboard. Before checking the incoming orders, he notices that a <strong>rider has already been waiting for 12 minutes</strong>. The food is packed and ready.</p>
          </div>

          <div class="journey-block">
            <p class="journey-body">He feels <strong>responsible</strong>, because making the rider wait any longer will delay the customer.</p>
          </div>

          <div class="journey-block">
            <p class="journey-body"><strong>"Let's dispatch this first."</strong></p>
          </div>

          <div class="journey-video-wrap">
            <div style="width:100%; aspect-ratio:16/10; background:#1a1a18; display:flex; align-items:center; justify-content:center; border:1px dashed rgba(200,169,110,0.3); border-radius:10px; color:#9e9a92;">
                *(Screenshot: Rider Waiting Screen)*
            </div>
          </div>
          <p class="journey-caption">He verifies the OTP and hands over the order.</p>

          <div class="journey-connector"></div>

          <div class="journey-title-box">
            <h2 class="journey-title">New Orders Start Arriving</h2>
          </div>

          <div class="journey-block">
            <p class="journey-body">Within seconds, multiple new orders begin arriving. Instead of accepting every order immediately, Ravi first checks whether the kitchen can handle the current workload. The kitchen stations are already busy.</p>
          </div>

          <div class="journey-block">
            <p class="journey-body">He feels <strong>slightly concerned</strong> because unrealistic delivery promises will only create problems later.</p>
          </div>

          <div class="journey-block">
            <p class="journey-body"><strong>"I'd rather promise the right time than disappoint customers."</strong></p>
          </div>

          <div class="journey-video-wrap">
            <div style="width:100%; aspect-ratio:16/10; background:#1a1a18; display:flex; align-items:center; justify-content:center; border:1px dashed rgba(200,169,110,0.3); border-radius:10px; color:#9e9a92;">
                *(Screenshot: Incoming Orders Screen)*
            </div>
          </div>
          <p class="journey-caption">He updates the preparation time before accepting the new orders.</p>

          <div class="journey-connector"></div>

          <div class="journey-title-box">
            <h2 class="journey-title">KitchenOS Spots a Pattern</h2>
          </div>

          <div class="journey-block">
            <p class="journey-body">As Ravi continues monitoring the kitchen, several new orders require similar preparation. Finding these opportunities manually during rush hour would take time.</p>
          </div>

          <div class="journey-block">
            <p class="journey-body">KitchenOS recommends creating a cooking batch. Ravi reviews the recommendation. Everything looks correct. He feels <strong>confident</strong>.</p>
          </div>

          <div class="journey-block">
            <p class="journey-body"><strong>"This saves me from checking every order one by one."</strong></p>
          </div>

          <div class="journey-video-wrap">
            <div style="width:100%; aspect-ratio:16/10; background:#1a1a18; display:flex; align-items:center; justify-content:center; border:1px dashed rgba(200,169,110,0.3); border-radius:10px; color:#9e9a92;">
                *(Screenshot: Batch Recommendation Screen)*
            </div>
          </div>
          <p class="journey-caption">He accepts the recommendation. The chefs begin preparing similar dishes together.</p>

          <div class="journey-connector"></div>

          <div class="journey-title-box">
            <h2 class="journey-title">A Similar Order Arrives</h2>
          </div>

          <div class="journey-block">
            <p class="journey-body">Another similar order appears. Ravi almost adds it to the existing batch.</p>
          </div>

          <div class="journey-block">
            <p class="journey-body">Before he does, KitchenOS explains that the current batch has already progressed too far. Adding another order now would delay every meal already being cooked.</p>
          </div>

          <div class="journey-block">
            <p class="journey-body">He pauses. <strong>"Starting a new batch is the better decision."</strong></p>
          </div>

          <div class="journey-video-wrap">
            <div style="width:100%; aspect-ratio:16/10; background:#1a1a18; display:flex; align-items:center; justify-content:center; border:1px dashed rgba(200,169,110,0.3); border-radius:10px; color:#9e9a92;">
                *(Screenshot: Cannot Add To Existing Batch Screen)*
            </div>
          </div>
          <p class="journey-caption">He creates a new batch instead.</p>

          <div class="journey-connector"></div>

          <div class="journey-title-box">
            <h2 class="journey-title">An Inventory Alert Appears</h2>
          </div>

          <div class="journey-block">
            <p class="journey-body">A new order arrives. KitchenOS immediately highlights that one ingredient is unavailable. Ravi feels <strong>concerned</strong>.</p>
          </div>
          
          <div class="journey-block">
            <p class="journey-body">If the kitchen starts cooking without resolving this, the customer may receive a call much later or the order may be cancelled.</p>
          </div>

          <div class="journey-block">
            <p class="journey-body"><strong>"I'll resolve this before the chefs begin cooking."</strong></p>
          </div>

          <div class="journey-video-wrap">
            <div style="width:100%; aspect-ratio:16/10; background:#1a1a18; display:flex; align-items:center; justify-content:center; border:1px dashed rgba(200,169,110,0.3); border-radius:10px; color:#9e9a92;">
                *(Screenshot: Inventory Warning Screen)*
            </div>
          </div>
          <p class="journey-caption">He calls the customer. The customer chooses a replacement item. Ravi updates the order. The kitchen starts cooking immediately.</p>

          <div class="journey-connector"></div>

          <div class="journey-title-box">
            <h2 class="journey-title">Orders Keep Moving</h2>
          </div>

          <div class="journey-block">
            <p class="journey-body">With every important decision completed, the kitchen continues working.</p>
          </div>

          <div class="journey-block">
            <p class="journey-body">Orders move from <strong>Incoming → Cooking → Ready → Packed</strong>. Riders collect them one after another. Ravi no longer feels like he's constantly chasing problems. Instead, KitchenOS brings the right information to him at exactly the right moment. He feels <strong>confident and in control</strong>.</p>
          </div>

          <div class="journey-block">
            <p class="journey-body"><strong>"The kitchen is busy... but everything is moving smoothly."</strong></p>
          </div>

          <div class="journey-video-wrap">
            <div style="width:100%; aspect-ratio:16/10; background:#1a1a18; display:flex; align-items:center; justify-content:center; border:1px dashed rgba(200,169,110,0.3); border-radius:10px; color:#9e9a92;">
                *(Screenshot: Cooking → Ready → Packed)*
            </div>
          </div>

          <div class="journey-connector"></div>

          <div class="journey-title-box">
            <h2 class="journey-title">Lunch Rush Completed</h2>
          </div>

          <div class="journey-block">
            <p class="journey-body">The last rider leaves the kitchen. Ravi looks at the dashboard one final time. No forgotten riders. No delayed batches. No unresolved inventory issues.</p>
          </div>

          <div class="journey-block">
            <p class="journey-body">The lunch rush was intense. But every important decision reached Ravi when he needed it most.</p>
          </div>

          <div class="journey-block">
            <p class="journey-body">He closes the dashboard feeling <strong>accomplished</strong>.</p>
          </div>

          <div class="journey-video-wrap">
            <div style="width:100%; aspect-ratio:16/10; background:#1a1a18; display:flex; align-items:center; justify-content:center; border:1px dashed rgba(200,169,110,0.3); border-radius:10px; color:#9e9a92;">
                *(Screenshot: Final Dashboard / Completed Orders)*
            </div>
          </div>

        </div>
      </section>

    </div>
  </main>

  <script>
    // Smooth scrolling for sidebar links
    document.querySelectorAll('.nav-link').forEach(link => {
      link.addEventListener('click', function(e) {
        e.preventDefault();
        const targetId = this.getAttribute('href');
        const targetElement = document.querySelector(targetId);
        
        if (targetElement) {
          window.scrollTo({
            top: targetElement.offsetTop - 40,
            behavior: 'smooth'
          });
          // Close mobile nav if open
          document.getElementById('sidebar').classList.remove('open');
          document.getElementById('navOverlay').classList.remove('open');
        }
      });
    });

    // Update active nav link on scroll
    window.addEventListener('scroll', () => {
      let current = '';
      const sections = document.querySelectorAll('section');
      
      sections.forEach(section => {
        const sectionTop = section.offsetTop;
        if (pageYOffset >= sectionTop - 200) {
          current = section.getAttribute('id');
        }
      });

      document.querySelectorAll('.nav-link').forEach(link => {
        link.classList.remove('active');
        if (link.getAttribute('href') === '#' + current) {
          link.classList.add('active');
        }
      });
    });

    // Mobile nav toggle
    const hamburger = document.getElementById('hamburger');
    const sidebar = document.getElementById('sidebar');
    const overlay = document.getElementById('navOverlay');

    if (hamburger && sidebar && overlay) {
      hamburger.addEventListener('click', () => {
        sidebar.classList.toggle('open');
        overlay.classList.toggle('open');
      });
      overlay.addEventListener('click', () => {
        sidebar.classList.remove('open');
        overlay.classList.remove('open');
      });
    }
  </script>
</body>
</html>'''

with open('C:/Users/dell/.gemini/antigravity/scratch/yalamarthy-portfolio/project-1.html', 'w', encoding='utf-8') as f:
    f.write(html_template)
