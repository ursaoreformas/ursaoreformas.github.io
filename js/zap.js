// >>> Preencha aqui o WhatsApp do Ursão (com DDD). Ex.: "11 91234-5678"
const WHATSAPP_NUMERO = "5511956068873";

const MENSAGEM = "Oi, Ursão! Quero um orçamento.";

// Devolve o link wa.me, ou null se o número não tiver de 10 a 13 dígitos.
function montarLink(numero) {
  let d = String(numero || "").replace(/\D/g, "");
  if (d.length === 10 || d.length === 11) d = "55" + d;
  if (d.length < 12 || d.length > 13 || !d.startsWith("55")) return null;
  return "https://wa.me/" + d + "?text=" + encodeURIComponent(MENSAGEM);
}

document.querySelectorAll("[data-zap]").forEach((el) => {
  const link = montarLink(WHATSAPP_NUMERO);
  if (link) {
    el.href = link;
    el.target = "_blank";
    el.rel = "noopener";
  } else {
    el.removeAttribute("href");
    el.setAttribute("aria-disabled", "true");
    el.classList.add("em-breve");
    const t = el.querySelector(".zap-texto");
    if (t) t.textContent = "WhatsApp em breve";
  }
});
