// Configurazione Firebase del portale L.M.
// Finché apiKey è vuoto il portale funziona in "modalità prova":
// i dati restano solo su questo dispositivo.
// Dopo aver creato il progetto Firebase, incolla qui i valori che trovi in
// Console Firebase > Impostazioni progetto > Le tue app > App web.
window.FIREBASE_CONFIG = {
  apiKey: "",
  authDomain: "",
  projectId: "",
  storageBucket: "",
  messagingSenderId: "",
  appId: ""
};

// Dominio usato per trasformare il nome utente in un indirizzo di accesso
// (es. "luca" diventa "luca@portale.lm"). L'utente si crea in
// Console Firebase > Authentication > Utenti > Aggiungi utente.
window.PORTALE_DOMINIO_UTENTI = "portale.lm";
