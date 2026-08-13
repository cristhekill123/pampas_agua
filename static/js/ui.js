document.addEventListener('DOMContentLoaded', function(){
  // Interactividad simple: hacer clic en el caño para activar animación de pulso
  const caño = document.querySelector('.faucet-svg');
  if(!caño) return;
  caño.addEventListener('click', ()=>{
    caño.classList.add('pulse');
    setTimeout(()=> caño.classList.remove('pulse'), 600);
  });
});
