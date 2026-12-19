import glob,os
S='fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"'
icons={
"catalog":'<rect x="4" y="3" width="16" height="18" rx="2.5"/><path d="M8 3v18"/><path d="M11.5 8h5M11.5 11.5h5M11.5 15h3"/>',
"offline":'<path d="M2.5 9.2a15 15 0 0 1 19 0"/><path d="M5.5 12.6a10.5 10.5 0 0 1 13 0"/><path d="M8.5 16a6 6 0 0 1 7 0"/><circle cx="12" cy="19.3" r=".9" fill="currentColor" stroke="none"/><path d="M3.5 3.5l17 17"/>',
"sync":'<path d="M20 11a8 8 0 0 0-14.2-4.2L4 8.5"/><path d="M4 4v4.5h4.5"/><path d="M4 13a8 8 0 0 0 14.2 4.2L20 15.5"/><path d="M20 20v-4.5h-4.5"/>',
"share":'<circle cx="18" cy="5.5" r="2.5"/><circle cx="6" cy="12" r="2.5"/><circle cx="18" cy="18.5" r="2.5"/><path d="M8.2 10.8l7.6-4M8.2 13.2l7.6 4"/>',
"pdf":'<path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8z"/><path d="M14 3v5h5"/><path d="M8.5 13h7M8.5 16.5h4.5"/>',
"whatsapp":'<path d="M12 3a9 9 0 0 0-7.8 13.5L3 21l4.6-1.2A9 9 0 1 0 12 3z"/><path d="M9 8.3c.3-.3.8-.3 1 0l.8 1.4c.2.3.1.6-.1.9l-.4.5c.6 1.2 1.5 2.1 2.7 2.7l.5-.4c.3-.2.6-.3.9-.1l1.4.8c.3.2.3.7 0 1-.5.6-1.2.9-2 .8-2.6-.4-5-2.8-5.4-5.4-.1-.8.1-1.5.6-2.2z"/>',
"phone":'<rect x="6.5" y="2.5" width="11" height="19" rx="2.5"/><path d="M10.5 5.5h3"/><path d="M11 18.5h2"/>',
"team":'<circle cx="9" cy="8" r="3.2"/><path d="M3 20c0-3.3 2.7-5.5 6-5.5s6 2.2 6 5.5"/><circle cx="17" cy="9" r="2.5"/><path d="M16.5 14.6c2.6.2 4.5 2.2 4.5 5"/>',
"search":'<circle cx="10.8" cy="10.8" r="6.3"/><path d="M15.4 15.4L20.5 20.5"/>',
"tag":'<path d="M3.5 12.2V5a1.5 1.5 0 0 1 1.5-1.5h7.2a1.5 1.5 0 0 1 1.1.4l7 7a1.5 1.5 0 0 1 0 2.1l-7.2 7.2a1.5 1.5 0 0 1-2.1 0l-7-7a1.5 1.5 0 0 1-.5-1z"/><circle cx="8" cy="8" r="1.4"/>',
"check-circle":'<circle cx="12" cy="12" r="9"/><path d="M8.2 12.3l2.6 2.6 5-5.3"/>',
"shield":'<path d="M12 3l7.5 2.8v5.4c0 4.6-3.1 8.3-7.5 9.8-4.4-1.5-7.5-5.2-7.5-9.8V5.8z"/><path d="M8.8 12.1l2.2 2.2 4.2-4.4"/>',
"truck":'<path d="M2.5 6.5A1.5 1.5 0 0 1 4 5h9.5v10.5H2.5z"/><path d="M13.5 8.5H17l3.5 3.8v3.2h-7"/><circle cx="6.5" cy="17.5" r="2"/><circle cx="17" cy="17.5" r="2"/><path d="M8.5 17.5h6.5"/>',
"invoice":'<path d="M6 3h12v18l-2-1.3-2 1.3-2-1.3-2 1.3-2-1.3L6 21z"/><path d="M9 8h6M9 11.5h6M9 15h3.5"/>',
"globe":'<circle cx="12" cy="12" r="9"/><path d="M3 12h18"/><path d="M12 3c2.6 2.5 3.8 5.5 3.8 9s-1.2 6.5-3.8 9c-2.6-2.5-3.8-5.5-3.8-9S9.4 5.5 12 3z"/>',
"layers":'<path d="M12 3l9 4.8-9 4.8-9-4.8z"/><path d="M3 12.2l9 4.8 9-4.8"/><path d="M3 16.4l9 4.8 9-4.8"/>',
"zap":'<path d="M13.2 2.5L4.5 13.5h6.7l-.9 8 8.7-11h-6.7z"/>',
"arrow-right":'<path d="M4.5 12h15"/><path d="M13.5 6l6 6-6 6"/>',
}
os.chdir('/workspace/brand-assets/icons')
for n,b in icons.items():
    open(f"{n}.svg","w").write(f'<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" {S}>\n  {b}\n</svg>\n')
names=sorted(icons)
cells=''.join(f'<div style="display:flex;flex-direction:column;align-items:center;gap:8px;font:14px Inter"><img src="file:///workspace/brand-assets/icons/{n}.svg" width="48" height="48">{n}</div>' for n in names)
open('/tmp/blbrand/icons.html','w').write(f'<body style="margin:0;background:#fff"><div style="display:grid;grid-template-columns:repeat(6,1fr);gap:24px;padding:30px;color:#2B2B2B">{cells}</div></body>')
print(len(icons))
