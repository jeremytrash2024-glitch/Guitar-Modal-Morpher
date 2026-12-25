/* v1874 — tablette : les écrans du téléphone, en grand. La page se dit plus étroite que la tablette, qui l'agrandit : couché ~804 px (gros), debout 520 px (l'accueil tient). Téléphone et ordinateur : rien. */
window._tab=(function(){ var M=document.querySelector('meta[name="viewport"]'), D=M?M.content:"", mis=D;
  function vise(W,H){ if(!(W>0&&H>0)) return 0; if(W>H) return H>=520?Math.min(804,Math.floor(590*W/H),W):0; return W>=560?520:0; }
  function regler(){ if(!M||!matchMedia("(pointer:coarse)").matches) return; var W=window.outerWidth||screen.width, H=window.outerHeight||screen.height, L=vise(W,H), c=L?"width="+L:D; if(c!==mis){ mis=c; M.content=c; } }
  try{ regler(); addEventListener("resize",regler); addEventListener("orientationchange",function(){ setTimeout(regler,60); setTimeout(regler,400); }); if(window.screen&&screen.orientation&&screen.orientation.addEventListener) screen.orientation.addEventListener("change",function(){ setTimeout(regler,60); }); }catch(e){}
  return {vise:vise, regler:regler, etat:function(){ return mis; }}; })();
