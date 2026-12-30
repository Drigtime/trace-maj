function creerFormulaire() {
  const f = FormApp.create('Tracé : signaler une erreur', true);
  f.setDescription("Le signalement est déjà rempli par l'app : appuie sur Envoyer. N'écris pas d'information personnelle.");
  f.setCollectEmail(false);
  try { f.setRequireLogin(false); } catch (e) {}
  const r = f.createResponse();
  [['Mouvement', 'MOUVEMENT'], ['Espace', 'ESPACE'], ['Étape', 'ETAPE'], ['Côté', 'COTE'], ['Problème', 'PROBLEME'],
   ['Commentaire', 'COMMENTAIRE'], ['Vidéo', 'VIDEO'], ["Version de l'app", 'VERSION'], ['Code', 'CODE']].forEach(([titre, mot]) => {
    const q = mot === 'COMMENTAIRE' ? f.addParagraphTextItem() : f.addTextItem();
    q.setTitle(titre);
    r.withItemResponse(q.createResponse(mot));
  });
  const t = SpreadsheetApp.create('Tracé : signalements');
  f.setDestination(FormApp.DestinationType.SPREADSHEET, t.getId());
  console.log('LIEN À DONNER À CLAUDE : ' + r.toPrefilledUrl());
  console.log('TABLEAU PRIVÉ : ' + t.getUrl());
}
