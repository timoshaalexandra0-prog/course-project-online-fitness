var boxData = [
  {group:'Нет опыта', n:67, q1:3.000, med:3.333, q3:4.000, lo:2.000, hi:5.000, out:[]},
  {group:'Пробовал',  n:49, q1:3.333, med:4.000, q3:4.333, lo:1.833, hi:5.000, out:[1.667]},
  {group:'Использует',n:48, q1:3.583, med:4.000, q3:4.333, lo:2.667, hi:5.000, out:[]}
];

module.exports = {
  render: Editor.wrapFn({
    fn: function(opts, boxData) {
      var w = opts.width, h = opts.height;
      var mT=20, mB=60, mL=60, mR=16;
      var pH = h-mT-mB, pW = w-mL-mR;
      var yMin=1, yMax=5.3;

      function yS(v) { return mT + pH*(1-(v-yMin)/(yMax-yMin)); }

      var svg = '';

      svg += '<text x="' + (mL - 36) + '" y="' + (mT + pH/2) + '" text-anchor="middle" dominant-baseline="central" fill="#aaa" font-size="11" font-family="system-ui,sans-serif">BI</text>';

      for (var t=1; t<=5; t++) {
        var y = yS(t);
        svg += '<line x1="'+mL+'" y1="'+y+'" x2="'+(w-mR)+'" y2="'+y+'" stroke="#E8E6DE" stroke-width="0.5"/>';
        svg += '<text x="'+(mL-8)+'" y="'+y+'" text-anchor="end" dominant-baseline="central" fill="#aaa" font-size="11" font-family="system-ui,sans-serif">'+t+'</text>';
      }

      var ng = boxData.length, gW = pW/ng;
      var bW = Math.min(gW*0.48, 70);

      for (var i=0; i<ng; i++) {
        var b = boxData[i];
        var cx = mL + gW*i + gW/2;
        var x1 = cx-bW/2, x2 = cx+bW/2;

        svg += '<line x1="'+cx+'" y1="'+yS(b.lo)+'" x2="'+cx+'" y2="'+yS(b.q1)+'" stroke="#666" stroke-width="1.5"/>';
        svg += '<line x1="'+cx+'" y1="'+yS(b.q3)+'" x2="'+cx+'" y2="'+yS(b.hi)+'" stroke="#666" stroke-width="1.5"/>';
        svg += '<line x1="'+(cx-bW*0.22)+'" y1="'+yS(b.lo)+'" x2="'+(cx+bW*0.22)+'" y2="'+yS(b.lo)+'" stroke="#666" stroke-width="1.5"/>';
        svg += '<line x1="'+(cx-bW*0.22)+'" y1="'+yS(b.hi)+'" x2="'+(cx+bW*0.22)+'" y2="'+yS(b.hi)+'" stroke="#666" stroke-width="1.5"/>';

        svg += '<rect x="'+x1+'" y="'+yS(b.q3)+'" width="'+bW+'" height="'+(yS(b.q1)-yS(b.q3))+'" fill="rgba(74,107,138,0.12)" stroke="#4A6B8A" stroke-width="1.5" rx="2"/>';

        svg += '<line x1="'+x1+'" y1="'+yS(b.med)+'" x2="'+x2+'" y2="'+yS(b.med)+'" stroke="#C4924A" stroke-width="2.5"/>';

        for (var j=0; j<b.out.length; j++) {
          svg += '<circle cx="'+cx+'" cy="'+yS(b.out[j])+'" r="3" fill="none" stroke="#4A6B8A" stroke-width="1"/>';
        }

        svg += '<text x="'+cx+'" y="'+(h-mB+18)+'" text-anchor="middle" fill="#555" font-size="12" font-weight="600" font-family="system-ui,sans-serif">'+b.group+'</text>';
        svg += '<text x="'+cx+'" y="'+(h-mB+34)+'" text-anchor="middle" fill="#aaa" font-size="10" font-family="system-ui,sans-serif">n='+b.n+'</text>';
      }

      return Editor.generateHtml('<svg width="'+w+'" height="'+h+'" viewBox="0 0 '+w+' '+h+'">'+svg+'</svg>');
    },
    args: [boxData]
  })
};
