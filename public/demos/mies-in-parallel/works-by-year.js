const filters=[...document.querySelectorAll('[data-years]')],cards=[...document.querySelectorAll('.year-card')];
for(const button of filters)button.addEventListener('click',()=>{
 const [min,max]=button.dataset.years.split('-').map(Number);
 for(const b of filters)b.setAttribute('aria-pressed',String(b===button));
 let count=0;
 for(const card of cards){const y=Number(card.dataset.year);card.hidden=button.dataset.years!=='all'&&(y<min||y>max);if(!card.hidden)count++;}
 document.querySelector('#year-count').textContent=count+'개 작품';
});
