package fr.trace.patinage;
import android.app.Activity;import android.content.*;import android.net.Uri;import android.os.Bundle;import android.webkit.*;import android.speech.tts.*;import android.view.WindowManager;import java.io.*;import java.util.Locale;
/** Affiche l'app web embarquée (assets/) ; le réseau ne sert qu'à lire version.json (voir maj.js). */
public class Main extends Activity{
  static final String H="trace.local";
  WebView w;ValueCallback<Uri[]> choix;String copie;
  /** Appelé par carnet.js : enregistre la copie du carnet là où l'utilisateur le choisit. */
  class Telephone{@JavascriptInterface public void enregistre(final String nom,final String texte){runOnUiThread(new Runnable(){public void run(){
    copie=texte;Intent i=new Intent(Intent.ACTION_CREATE_DOCUMENT).addCategory(Intent.CATEGORY_OPENABLE).setType("application/json").putExtra(Intent.EXTRA_TITLE,nom);
    try{startActivityForResult(i,2);}catch(ActivityNotFoundException e){fini(false);}}});}
    /** Appelé par signaler.js : ouvre le menu de partage du téléphone. */
    @JavascriptInterface public void partage(final String texte){runOnUiThread(new Runnable(){public void run(){
      try{startActivity(Intent.createChooser(new Intent(Intent.ACTION_SEND).setType("text/plain").putExtra(Intent.EXTRA_TEXT,texte),null));}catch(ActivityNotFoundException e){}}});}
    @JavascriptInterface public boolean parle(final String t,final double v,final String k){if(etat==2||!k.matches("\\d+"))return false;
      runOnUiThread(new Runnable(){public void run(){vite=(float)v;prepare();if(etat==1)dit(t,k);else attente=new String[]{t,k};}});return true;}
    @JavascriptInterface public void tais(){runOnUiThread(new Runnable(){public void run(){attente=null;if(voix!=null)voix.stop();}});}
    @JavascriptInterface public void eveil(final boolean on){runOnUiThread(new Runnable(){public void run(){
      if(on)getWindow().addFlags(WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON);else getWindow().clearFlags(WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON);}});}}
  /** Voix du mode patinoire. etat : 0 en attente, 1 prête, 2 absente. */
  TextToSpeech voix;volatile int etat;String[] attente;float vite=1;
  void prepare(){if(voix!=null)return;voix=new TextToSpeech(this,new TextToSpeech.OnInitListener(){public void onInit(int s){
    if(s!=TextToSpeech.SUCCESS){etat=2;return;}
    int l=voix.setLanguage(Locale.FRANCE);etat=l==TextToSpeech.LANG_MISSING_DATA||l==TextToSpeech.LANG_NOT_SUPPORTED?2:1;
    voix.setOnUtteranceProgressListener(new UtteranceProgressListener(){public void onStart(String i){}public void onError(String i){onDone(i);}
      public void onDone(final String i){runOnUiThread(new Runnable(){public void run(){if(w!=null)w.evaluateJavascript("window.voixFinie&&voixFinie("+i+")",null);}});}});
    if(etat==1&&attente!=null)dit(attente[0],attente[1]);attente=null;}});}
  void dit(String t,String k){voix.setSpeechRate(vite);voix.speak(t,TextToSpeech.QUEUE_FLUSH,null,k);}
  protected void onPause(){super.onPause();if(voix!=null)voix.stop();}
  protected void onDestroy(){if(voix!=null){voix.shutdown();voix=null;}super.onDestroy();}
  void fini(boolean ok){copie=null;w.evaluateJavascript("window.carnetSauve&&carnetSauve("+ok+")",null);}
  static String type(String p){
    if(p.endsWith(".html"))return "text/html";if(p.endsWith(".css"))return "text/css";if(p.endsWith(".js"))return "text/javascript";
    if(p.endsWith(".png"))return "image/png";if(p.endsWith(".woff2"))return "font/woff2";return "application/json";}
  public void onCreate(Bundle b){
    super.onCreate(b);w=new WebView(this);setContentView(w);
    w.getSettings().setJavaScriptEnabled(true);w.getSettings().setDomStorageEnabled(true);
    w.addJavascriptInterface(new Telephone(),"Telephone");
    w.setWebViewClient(new WebViewClient(){
      public WebResourceResponse shouldInterceptRequest(WebView v,WebResourceRequest r){
        Uri u=r.getUrl();if(!H.equals(u.getHost()))return null;
        String p=u.getPath().substring(1);if(p.length()==0)p="index.html";
        try{return new WebResourceResponse(type(p),"utf-8",getAssets().open(p));}
        catch(IOException e){return new WebResourceResponse("text/plain","utf-8",404,"Not found",null,new ByteArrayInputStream(new byte[0]));}}
      public boolean shouldOverrideUrlLoading(WebView v,String u){
        if(H.equals(Uri.parse(u).getHost()))return false;
        try{startActivity(new Intent(Intent.ACTION_VIEW,Uri.parse(u)));}catch(ActivityNotFoundException e){}
        return true;}
    });
    w.setWebChromeClient(new WebChromeClient(){
      public boolean onShowFileChooser(WebView v,ValueCallback<Uri[]> c,FileChooserParams f){
        if(choix!=null)choix.onReceiveValue(null);choix=c;
        Intent i=new Intent(Intent.ACTION_GET_CONTENT).addCategory(Intent.CATEGORY_OPENABLE).setType(f.getAcceptTypes()!=null&&f.getAcceptTypes().length>0&&f.getAcceptTypes()[0].startsWith("video")?"video/*":"*/*");
        try{startActivityForResult(i,1);}catch(ActivityNotFoundException e){choix=null;c.onReceiveValue(null);}
        return true;}
    });
    prepare();
    if(b!=null)w.restoreState(b);else w.loadUrl("https://"+H+"/");}
  protected void onSaveInstanceState(Bundle b){super.onSaveInstanceState(b);w.saveState(b);}
  protected void onActivityResult(int q,int r,Intent d){
    if(q==2){boolean ok=false;if(r==RESULT_OK&&d!=null&&d.getData()!=null&&copie!=null)try{OutputStream o=getContentResolver().openOutputStream(d.getData(),"w");o.write(copie.getBytes("UTF-8"));o.close();ok=true;}catch(Exception e){}
      fini(ok);return;}
    if(q!=1||choix==null)return;
    choix.onReceiveValue(r==RESULT_OK&&d!=null&&d.getData()!=null?new Uri[]{d.getData()}:null);choix=null;}
  public void onBackPressed(){if(w.canGoBack())w.goBack();else super.onBackPressed();}
}
