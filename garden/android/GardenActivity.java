package de.heikeamthor.gartenabenteuer.testblick;

import android.app.Activity;
import android.content.Intent;
import android.graphics.Color;
import android.net.Uri;
import android.os.Build;
import android.os.Bundle;
import android.webkit.*;
import android.view.*;
import android.widget.*;
import java.util.Collections;
import java.io.*;

public final class GardenActivity extends Activity {
    private static final String BASE="https://appassets.androidplatform.net/";
    private WebView page;
    @Override public void onCreate(Bundle state) {
        super.onCreate(state);
        FrameLayout root=new FrameLayout(this);
        root.setBackgroundColor(Color.rgb(241,240,229));
        if(Build.VERSION.SDK_INT>=30){
            getWindow().setDecorFitsSystemWindows(false);
            root.setOnApplyWindowInsetsListener((v,insets)->{
                android.graphics.Insets a=insets.getInsets(WindowInsets.Type.systemBars()|WindowInsets.Type.displayCutout()|WindowInsets.Type.ime());
                v.setPadding(a.left,a.top,a.right,a.bottom);
                return WindowInsets.CONSUMED;
            });
        }
        setContentView(root);
        page=new WebView(this);
        root.addView(page,new FrameLayout.LayoutParams(-1,-1));
        WebSettings settings=page.getSettings();
        settings.setAllowFileAccess(false);
        settings.setAllowContentAccess(false);
        settings.setJavaScriptEnabled(true);
        settings.setDomStorageEnabled(true);
        settings.setTextZoom(100);
        settings.setMediaPlaybackRequiresUserGesture(false);
        settings.setMixedContentMode(WebSettings.MIXED_CONTENT_NEVER_ALLOW);
        page.setWebViewClient(new WebViewClient(){
            @Override public WebResourceResponse shouldInterceptRequest(WebView view, WebResourceRequest request){
                String url=request.getUrl().toString();
                if(url.startsWith(BASE)){
                    String name=url.substring(BASE.length());
                    if(name.matches("index[.]html|[0-9]{2}[.](webp|png|mp4|webm)")){
                        String ext=name.substring(name.indexOf('.')+1);
                        String mime=ext.equals("html")?"text/html":(ext.equals("mp4")||ext.equals("webm")?"video/":"image/")+ext;
                        try{return new WebResourceResponse(mime,ext.equals("html")?"UTF-8":null,getAssets().open(name));}
                        catch(IOException ignored){}
                    }
                }
                return new WebResourceResponse("text/plain","UTF-8",404,"Not Found",Collections.emptyMap(),new ByteArrayInputStream(new byte[0]));
            }
            @Override public boolean shouldOverrideUrlLoading(WebView w, WebResourceRequest r){
                String url=r.getUrl().toString();
                if(url.equals(BASE+"index.html"))return false;
                boolean mail=url.equals("mailto:lesespiele.heike.amthor@gmx.de");
                if(mail||url.equals("https://lesespiele.heike-amthor.de/")||url.equals("https://lesespiele.heike-amthor.de/impressum")||url.equals("https://lesespiele.heike-amthor.de/datenschutz")||url.equals("https://play.google.com/store/apps/developer?id=Heike+Amthor")){
                    try{startActivity(new Intent(mail?Intent.ACTION_SENDTO:Intent.ACTION_VIEW,Uri.parse(url)));}
                    catch(android.content.ActivityNotFoundException e){Toast.makeText(GardenActivity.this,"Keine passende App gefunden.",Toast.LENGTH_LONG).show();}
                }
                return true;
            }
        });
        if(Build.VERSION.SDK_INT>=33)getOnBackInvokedDispatcher().registerOnBackInvokedCallback(0,this::back);
        page.loadUrl(BASE+"index.html");
    }
    private void back(){page.evaluateJavascript("window.gartenBack && window.gartenBack()", result->{if(!"true".equals(result))moveTaskToBack(true);});}
    @Override public void onBackPressed(){back();}
    @Override protected void onPause(){page.evaluateJavascript("typeof saveGame==='function' && saveGame()",null);page.onPause();super.onPause();}
    @Override protected void onResume(){super.onResume();page.onResume();}
    @Override protected void onDestroy(){page.destroy();super.onDestroy();}
}
