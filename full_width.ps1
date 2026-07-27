$content = Get-Content 'C:\Users\dell\.gemini\antigravity\scratch\yalamarthy-portfolio\project-1.html' -Raw

$targetHTML = @"
          <div class="evo-card" style="display: block;">
            <h3 class="evo-card-title">Designing Around Decisions Instead of Information</h3>
            <h4 style="color:var(--accent); font-size: 0.9rem; margin-top:5px; margin-bottom:20px; font-weight:600;">Final Dashboard</h4>
            
            <div style="float: right; width: 48%; margin-left: 24px; margin-bottom: 12px; margin-top: 5px;">
              <div style="width:100%; position:relative; border-radius:12px; overflow:hidden; box-shadow: 0 20px 40px rgba(0,0,0,0.5), 0 0 0 1px rgba(200,169,110,0.2); background:#1a1a18; display:flex; flex-direction:column;">
"@

$replacementHTML = @"
          <div class="evo-card" style="display: block;">
            <h3 class="evo-card-title">Designing Around Decisions Instead of Information</h3>
            <h4 style="color:var(--accent); font-size: 0.9rem; margin-top:5px; margin-bottom:20px; font-weight:600;">Final Dashboard</h4>
            
            <div style="width: 100%; margin-top: 24px; margin-bottom: 32px;">
              <div style="width:100%; position:relative; border-radius:12px; overflow:hidden; box-shadow: 0 20px 40px rgba(0,0,0,0.5), 0 0 0 1px rgba(200,169,110,0.2); background:#1a1a18; display:flex; flex-direction:column;">
"@

$content = $content.Replace($targetHTML, $replacementHTML)

Set-Content 'C:\Users\dell\.gemini\antigravity\scratch\yalamarthy-portfolio\project-1.html' $content -Encoding utf8
