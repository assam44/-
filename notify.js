// زر الإشعارات (OneSignal). ما يظهر شي لين ينحط معرف التطبيق هنا
const APP_ID='';
(()=>{
 const box=document.getElementById('notify');if(!APP_ID||!box)return;
 const ios=/iPhone|iPad|iPod/.test(navigator.userAgent)||(navigator.platform==='MacIntel'&&navigator.maxTouchPoints>1);
 const app=matchMedia('(display-mode: standalone)').matches||navigator.standalone===true;
 const css=document.createElement('style');css.textContent='#notify{background:#073f4c;color:#fff;padding:28px max(5vw,16px)}#notify>div{max-width:820px;margin:auto}#notify button{width:100%;font-size:19px;min-height:54px;margin-top:14px}#notify li{padding:4px 0}#notify ol{list-style:arabic-indic;padding-inline-start:26px;margin-top:8px}';document.head.append(css);
 const say=(h,b)=>{box.hidden=false;box.innerHTML='<div><h2>'+h+'</h2>'+b+'</div>'};
 if(ios&&!app)return say('تبي توصلك إشعارات الرحلة؟','<ol><li>افتح الصفحة في سفاري، واضغط زر المشاركة.</li><li>اختر «إضافة إلى الشاشة الرئيسية».</li><li>افتح الموقع من الأيقونة الجديدة، وبتلقى هنا زر تفعيل الإشعارات.</li></ol>');
 if(!('Notification' in window)||!('serviceWorker' in navigator)||!('PushManager' in window))return;
 const denied=()=>say('الإشعارات مقفلة','<p>'+(ios?'افتح إعدادات الجوال، ثم الإشعارات، ثم «رحلة حسان»، وفعّل السماح.':'افتح إعدادات الموقع في المتصفح واسمح بالإشعارات، ثم حدّث الصفحة.')+'</p>');
 const on=()=>say('الإشعارات مفعّلة','<p>بيوصلك كل جديد عن الرحلة.</p>');
 const ask=(O,err)=>{say('خلك على اطلاع','<p>فعّل الإشعارات ويوصلك كل جديد عن الرحلة.</p><button type="button">فعّل الإشعارات</button><p role="alert">'+(err||'')+'</p>');
  box.querySelector('button').onclick=async e=>{e.target.disabled=true;try{await O.User.PushSubscription.optIn()}catch(x){}
   if(Notification.permission==='denied')denied();else if(Notification.permission==='granted'&&O.User.PushSubscription.optedIn)on();else ask(O,'ما تفعّلت. جرّب مرة ثانية.')}};
 (window.OneSignalDeferred=window.OneSignalDeferred||[]).push(async O=>{
  await O.init({appId:APP_ID,serviceWorkerPath:'-/push/OneSignalSDKWorker.js',serviceWorkerParam:{scope:'/-/push/'}});
  if(Notification.permission==='denied')denied();else if(O.User.PushSubscription.optedIn)on();else ask(O);
 });
 const s=document.createElement('script');s.src='https://cdn.onesignal.com/sdks/web/v16/OneSignalSDK.page.js';s.defer=true;document.head.append(s);
})();
