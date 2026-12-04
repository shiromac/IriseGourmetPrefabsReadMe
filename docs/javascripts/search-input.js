// Material observes keyup. Pasting from a menu or committing text from a
// software keyboard can change the query without releasing a physical key.
function updateSearchQuery(event) {
  if (event.isComposing || !event.target.matches('[data-md-component="search-query"]')) return;
  event.target.dispatchEvent(new Event("keyup"));
}

document.addEventListener("input", updateSearchQuery);
document.addEventListener("compositionend", updateSearchQuery);
