let jobsCache = [];
const $ = id => document.getElementById(id);
async function loadJobs(){
  try{
    const res=await fetch('/jobs'); if(!res.ok) throw new Error('Could not load jobs');
    jobsCache=await res.json();
    $('total').textContent=jobsCache.length;
    $('published').textContent=jobsCache.filter(j=>j.status==='Published').length;
    $('drafts').textContent=jobsCache.filter(j=>j.status!=='Published').length;
    $('jobs').innerHTML=jobsCache.length?jobsCache.map(j=>`
      <article class="job"><div><h3>${esc(j.title)}</h3><p>${esc(j.company)} · ${esc(j.location)} · ${esc(j.experience||'Experience not specified')} · ${esc(j.salary||'Salary not specified')}</p></div>
      <div class="actions"><span class="pill">${esc(j.status)}</span><button onclick="editJob(${j.id})">Edit</button><button onclick="togglePublish(${j.id})">${j.status==='Published'?'Unpublish':'Publish'}</button><button onclick="removeJob(${j.id})">Delete</button></div></article>`).join(''):'<div class="empty">No jobs yet. Create your first listing or ask Claude to add one through MCP.</div>';
  }catch(e){$('jobs').innerHTML='<div class="empty">Could not connect to the server. Please refresh.</div>'}
}
function esc(v){return String(v??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]))}
function openCreate(){ $('modalTitle').textContent='Create a job'; $('jobId').value=''; ['title','company','location','experience','salary','description','responsibilities','skills'].forEach(x=>$(x).value=''); $('status').value='Draft'; $('modal').classList.add('show')}
function closeModal(){$('modal').classList.remove('show')}
function editJob(id){const j=jobsCache.find(x=>x.id===id);if(!j)return;openCreate();$('modalTitle').textContent='Edit job';$('jobId').value=id;['title','company','location','experience','salary','description','responsibilities','skills','status'].forEach(x=>$(x).value=j[x]|| (x==='status'?'Draft':''))}
async function saveJob(e){e.preventDefault();const id=$('jobId').value;const data={};['title','company','location','experience','salary','description','responsibilities','skills','status'].forEach(x=>data[x]=$(x).value);const res=await fetch(id?`/jobs/${id}`:'/jobs',{method:id?'PUT':'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(data)});if(!res.ok){alert('Could not save job. Check the required fields.');return}closeModal();loadJobs()}
async function togglePublish(id){const j=jobsCache.find(x=>x.id===id);const data={...j,status:j.status==='Published'?'Draft':'Published'};const res=await fetch(`/jobs/${id}`,{method:'PUT',headers:{'Content-Type':'application/json'},body:JSON.stringify(data)});if(res.ok)loadJobs();else alert('Could not update status')}
async function removeJob(id){if(!confirm('Delete this job listing?'))return;const res=await fetch(`/jobs/${id}`,{method:'DELETE'});if(res.ok)loadJobs();else alert('Could not delete job')}
loadJobs();
