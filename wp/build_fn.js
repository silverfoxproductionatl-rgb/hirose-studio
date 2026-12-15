async function(key, pid, marker){
  // Wait for the Elementor editor of this page.
  for(let i=0;i<40&&!(window.elementor&&elementor.elements&&elementor.getPreviewContainer&&elementor.getPreviewContainer());i++) await new Promise(r=>setTimeout(r,1000));
  // Fetch the built pages (wait until the GitHub Pages copy has the new version).
  let D;
  for(let i=0;i<20;i++){
    try{ D=await (await fetch('https://silverfoxproductionatl-rgb.github.io/hirose-studio/wp/pages.json?'+Date.now())).json();
      if(!marker||JSON.stringify(D.pages[key]).includes(marker)) break; }catch(e){}
    await new Promise(r=>setTimeout(r,6000));
  }
  const nonce=await (await fetch('/wp-admin/admin-ajax.php?action=rest-nonce')).text();
  // Map every media URL to its attachment id.
  const map={};
  for(let p=1;p<40;p++){
    const r=await fetch('/wp-json/wp/v2/media?per_page=100&page='+p+'&_fields=id,source_url',{headers:{'X-WP-Nonce':nonce}});
    if(!r.ok) break; const j=await r.json(); if(!j.length) break;
    j.forEach(m=>{ map[m.source_url]=m.id; });
  }
  const els=JSON.parse(JSON.stringify(D.pages[key])), missing=[];
  (function walk(o){
    if(Array.isArray(o)){ o.forEach(walk); return; }
    if(!o||typeof o!=='object') return;
    if(typeof o.url==='string'&&'id' in o&&o.id===''&&/\/wp-content\/uploads\//.test(o.url)){
      if(map[o.url]) o.id=map[o.url]; else missing.push(o.url);
    }
    if(o.settings&&o.settings.image&&o.widgetType==='image') o.settings.image_size='medium_large';
    Object.keys(o).forEach(k=>walk(o[k]));
  })(els);
  // Replace the page content and save.
  while(elementor.elements.length) elementor.elements.remove(elementor.elements.at(0));
  const c=elementor.getPreviewContainer();
  els.forEach((m,i)=>$e.run('document/elements/create',{container:c,model:m,options:{at:i}}));
  await $e.run('document/save/default');
  const pg=await (await fetch('/wp-json/wp/v2/pages/'+pid+'?_fields=modified,status',{headers:{'X-WP-Nonce':nonce}})).json();
  return [key, els.length, [...new Set(missing)], pg];
}
