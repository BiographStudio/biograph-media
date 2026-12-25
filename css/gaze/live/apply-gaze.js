// AI Productions: το film στις 2 νέες σελίδες και τα 2 sections στη θέση του «How a project starts» στα Capabilities
window.gazeCap=function(h,t){const A='<section class="how paper" id="how">';if(h.split(A).length!==2)throw 'how';const i=h.indexOf(A),j=h.indexOf('</section>',i)+10;return h.slice(0,i)+t+h.slice(j)};
