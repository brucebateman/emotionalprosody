# EmotionalProsody.ai

Machines that hear how you feel — emotional prosody AI: what it reads, where it helps (elder care, education, telemedicine, physical AI), and where it must stop. Single-page static site (`index.html`), styled to match elderlycare.io. Sister sites: [bateman.ai](https://www.bateman.ai), [lifein2030.ai](https://www.lifein2030.ai), [lifein2035.ai](https://lifein2035.ai), [elderlycare.io](https://www.elderlycare.io). affectiveprosody.ai should redirect here.

## Publishing (GitHub Pages)
1. Create repo `brucebateman/emotionalprosody`, push this folder to `main`.
2. Settings → Pages → deploy from `main`, root. Custom domain `www.emotionalprosody.ai` (CNAME file included).
3. GoDaddy DNS for emotionalprosody.ai: `www` CNAME → `brucebateman.github.io`; apex A records → GitHub Pages (185.199.108.153, .109.153, .110.153, .111.153). Enable Enforce HTTPS once the certificate issues.
4. GoDaddy forwarding: affectiveprosody.ai (+ .com pair) → https://www.emotionalprosody.ai.
