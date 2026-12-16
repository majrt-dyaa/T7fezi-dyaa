# ربط اسم الطالب بالمتصفح من Firebase Console

**مسودة للمراجعة فقط. لا تلصق المقطع أدناه مكان قواعد الموقع.** لم تصل بعد نسخة القواعد المنشورة، ولا يمكن ضمان صلاحيات الأسابيع والإخفاء بتخمينها. نحتاج النسخة الكاملة من تبويب Rules، دون رموز مكوكات أو بيانات طلاب. بعد دمجها مع هذا التغيير ومراجعتها، سيحل النص الكامل محل المسودة.

## خطوات المالك من الآيباد

1. قبل دمج الطلب، من «الإدارة ← المجموعات والرموز» جدّد كل رمز أقصر من ستة أرقام وأبلغ طلابه بشكل خاص. تغيير الرمز ينهي جلسات الرمز القديم. لا يمكن معرفة الطول من التجزئة.
2. افتح الموقع الحالي كمدير واتركه مفتوحًا حتى تكتمل المزامنة. من Firebase Console ← Firestore Database ← Data تأكد أن مستندات term_gm تحمل معرّفات طلاب كل مكوك في s وأن term_scope تطابق طلاب كل مشرف. انتظر المزامنة أيضًا بعد نقل طالب أو تغيير المشرف. لا تعدّل حقول الطلاب أو الأسابيع.
3. افتح Firestore Database ← Rules. انسخ النص المنشور كاملًا واحفظ نسخة مؤرخة للرجوع ثم أرسله للمراجعة. ينبغي إبقاء دوال قراءة الأسابيع والتحقق من الجلسة وسائر صلاحيات المشروع، واستبدال أحكام المسارين المتداخلين دون توسيع أي سماح عام.
4. **بعد استلام النص الكامل واعتماده فقط**، الصق النص الكامل في محرر Rules، وراجع الفرق ورسائل المحرر. اختبر أولًا في مشروع تجريبي مستقل. بعد موافقة المالك، اضغط Publish للقواعد قبل دمج الواجهة. لا تحتاج دالة سحابية أو جهاز كمبيوتر. اختبر دخول الواجهة السابقة بجلسة جديدة قبل إتاحة الواجهة المحدثة. بعد ربط الاسم، على الطالب تحديث أي تبويب يستخدم النسخة القديمة.
5. جرّب على متصفحين مختلفين تسجيل الاسم نفسه، والخروج المؤكد ثم دخول أخ آخر، وفك الربط من المشرف، ورفض مشرف خارج النطاق، ومنع إعادة الحجز التلقائي من الجلسة الملغاة. تحقق من الترحيل والإخفاء والأسابيع المعتمدة. إن فشل الفحص أوقف الانتقال. للرجوع بعد النشر أعد إصدار الواجهة السابق والقواعد المحفوظة معًا. النسخة السابقة لا تفرض الربط.

## للمراجع قبل إعداد النص الكامل

هذا المقطع داخل match /databases/{database}/documents. يجب مطابقة تعريفات المالك والمدير والمشرف وحماية مستندات الصلاحيات مع القواعد المنشورة. يعتمد على حقول المشروع الحالية. احذف أي سماح متداخل أوسع للمسارين عند الدمج. القواعد المتطابقة تتحد بالسماح، فلا يلغي المنع سماحًا آخر.

```javascript
function seatSelf(uid) {
  return request.auth != null && request.auth.uid == uid
    && request.auth.token.firebase.sign_in_provider == 'anonymous';
}
function seatManager(sid) {
  let u = request.auth.uid;
  let admin = /databases/$(database)/documents/admins/$(u);
  let scope = /databases/$(database)/documents/term_scope/$(u);
  return u == 'Ycq9SBu9zMND4sfXEfaEPEGT64q2'
    || (exists(admin) && (get(admin).data.get('role', 'admin') in ['owner', 'admin']
      || (exists(scope) && sid in get(scope).data.s)));
}
function seatCode(d) {
  return d.g is string && d.k is string
    && d.k == get(/databases/$(database)/documents/term_secret/$(d.g)).data.k;
}
function seatPair(uid, d) {
  let c = getAfter(/databases/$(database)/documents/term_claim/$(d.sid)).data;
  return c.uid == uid && c.g == d.g;
}
function seatCreate(sid, c) {
  let path = /databases/$(database)/documents/term_sess/$(request.auth.uid);
  let before = get(path).data;
  let after = getAfter(path).data;
  return seatSelf(c.uid) && c.keys().hasOnly(['uid','g','at'])
    && c.at == request.time && c.g == before.g && seatCode(before)
    && sid in get(/databases/$(database)/documents/term_gm/$(c.g)).data.s
    && !('sid' in before) && after.sid == sid && after.g == c.g;
}
function seatSession(uid, d) {
  return seatSelf(uid) && d.keys().hasOnly(['g','k','at','sid'])
    && d.at is int && seatCode(d)
    && (!('sid' in d) || (d.sid is string && seatPair(uid,d)));
}
function seatDeleteSession(uid, sid) {
  let claim = /databases/$(database)/documents/term_claim/$(sid);
  return (seatSelf(uid) || seatManager(sid))
    && get(claim).data.uid == uid && !existsAfter(claim);
}
match /term_sess/{uid} {
  allow get: if seatSelf(uid);
  allow create: if seatSession(uid,request.resource.data)
    && !('sid' in request.resource.data);
  allow update: if seatSession(uid,request.resource.data)
    && (!('sid' in resource.data) || request.resource.data.sid == resource.data.sid);
  allow delete: if request.auth != null && (
    (!('sid' in resource.data) && seatSelf(uid))
    || ('sid' in resource.data && seatDeleteSession(uid,resource.data.sid)));
  allow list: if false;
}
match /term_claim/{sid} {
  allow get: if request.auth != null && (seatManager(sid)
    || (resource != null && seatSelf(resource.data.uid)
      && seatCode(get(/databases/$(database)/documents/term_sess/$(request.auth.uid)).data)));
  allow create: if request.auth != null && seatCreate(sid,request.resource.data);
  allow delete: if request.auth != null
    && (seatSelf(resource.data.uid) || seatManager(sid))
    && get(/databases/$(database)/documents/term_sess/$(resource.data.uid)).data.sid == sid
    && !existsAfter(/databases/$(database)/documents/term_sess/$(resource.data.uid));
  allow list, update: if false;
}
```

## سلوك الربط

- الجلسة تكتب تجزئة الرمز فقط. يتحقق العميل من ستة أرقام. القواعد تقارن التجزئة بسرّ المكوك ولا تعرف عدد أرقام الأصل. انتظار الدقيقة بعد خمس محاولات خاص بتبويب المتصفح.
- عند تأكيد الاسم ينشئ العميل الحجز ويضيف sid للجلسة في دفعة واحدة. الحجز السابق غير قابل للتعديل. الترحيل التلقائي يستلزم جلسة أصلية سارية. لا تعاد كتابة الحجز لمجرد إعادة التحميل.
- خروج الطالب المؤكد أو فك الربط من الإدارة يحذف الحجز والجلسة معًا. لا يكفي إغلاق التبويب. مسح بيانات المتصفح أو تغيير الجوال يتطلب فكّ الربط. افعل ذلك قبل أرشفة الطالب أو نقله.
- يعرض المشرف حالة الربط بقراءة منفردة لكل طالب عند فتح القسم. لا يُعرض معرّف صاحب الحجز. الربط بحساب المتصفح المجهول، وليس تحققًا من الهوية الفعلية أو عزلًا لبيانات كل طالب داخل مستندات الأسابيع المشتركة.
