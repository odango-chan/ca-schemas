const state={packages:[],filter:"all",query:""};
const root=document.getElementById("packages");
const count=document.getElementById("count");
const search=document.getElementById("search");
function render(){
  const q=state.query.toLowerCase();
  const items=state.packages.filter(p=>{
    const text=[p.id,p.name,p.summary,p.contractKind,...(p.specifications||[]).map(s=>s.id+" "+s.version)].join(" ").toLowerCase();
    const filterOk=state.filter==="all"||(state.filter==="openapi-bundle"&&p.contractKind==="openapi-bundle")||p.status===state.filter;
    return filterOk&&text.includes(q);
  });
  count.textContent=items.length+" package"+(items.length===1?"":"s");
  root.replaceChildren();
  if(!items.length){const e=document.createElement("div");e.className="empty";e.textContent="No packages match this search.";root.append(e);return;}
  for(const p of items){
    const card=document.createElement("article");card.className="package";
    const top=document.createElement("div");top.className="package-top";
    const kind=document.createElement("span");kind.className="kind";kind.textContent=p.contractKind.replaceAll("-"," ");
    const status=document.createElement("span");status.className="status "+p.status;status.textContent=p.status;
    top.append(kind,status);
    const title=document.createElement("h3");title.textContent=p.name;
    const summary=document.createElement("p");summary.textContent=p.summary;
    const meta=document.createElement("div");meta.className="meta";
    [p.id,"v"+p.version,...p.openapiVersions.map(v=>"OAS "+v)].forEach(value=>{const chip=document.createElement("span");chip.textContent=value;meta.append(chip);});
    card.append(top,title,summary,meta);
    if(!p.releaseEnabled||p.rightsStatus!=="approved"){
      const note=document.createElement("p");note.className="notice";note.textContent="Candidate · not available as a public release yet";card.append(note);
    }
    root.append(card);
  }
}
search.addEventListener("input",e=>{state.query=e.target.value;render();});
document.getElementById("filters").addEventListener("click",e=>{
  const button=e.target.closest("button[data-filter]");if(!button)return;
  state.filter=button.dataset.filter;
  document.querySelectorAll(".filter").forEach(b=>b.classList.toggle("active",b===button));
  render();
});
fetch("./catalog.json").then(r=>{if(!r.ok)throw new Error("catalog unavailable");return r.json();}).then(data=>{
  state.packages=data.packages||[];render();
}).catch(()=>{
  count.textContent="Catalog unavailable";
  root.innerHTML='<div class="empty">The catalog has not been built or deployed yet.</div>';
});
