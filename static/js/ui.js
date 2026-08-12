document.addEventListener('DOMContentLoaded', function(){
  // Simple interaction: click faucet to toggle a pulse animation
  const faucet = document.querySelector('.faucet-svg');
  if(!faucet) return;
  faucet.addEventListener('click', ()=>{
    faucet.classList.add('pulse');
    setTimeout(()=> faucet.classList.remove('pulse'), 600);
  });
});
