document.addEventListener('submit',e=>{if(e.target.id.includes('newsletter'))e.preventDefault()},true);
window.bbOpenFilm=()=>{const d=document.getElementById('bb-preview-player'),v=document.getElementById('bb-hopin-film');if(!d)return;if(!d.open)d.showModal();if(v)v.play().catch(()=>{});};
document.addEventListener('click',e=>{if(e.detail===0&&e.target.closest('#home-reel-video-watch-btn'))window.bbOpenFilm();});
document.addEventListener('close',e=>{if(e.target.id==='bb-preview-player')e.target.querySelector('video')?.pause();},true);
