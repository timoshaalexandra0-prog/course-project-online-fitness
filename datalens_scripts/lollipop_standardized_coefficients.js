var items = [
  {code:'PU',  beta:0.415, sig:true},  {code:'HAB', beta:0.307, sig:true},
  {code:'HM',  beta:0.191, sig:true},  {code:'PEOU',beta:0.129, sig:true},
  {code:'SI',  beta:0.067, sig:false}, {code:'FC',  beta:0.067, sig:false},
  {code:'PV',  beta:0.005, sig:false}
];

module.exports = {
  render: Editor.wrapFn({
    fn: function(opts, items) {
      var w = opts.width, h = opts.height;
      var mT = 20, mB = 52, mL = 58, mR = 80;
      var pW = w - mL - mR, pH = h - mT - mB;
      var n = items.length, rowH = pH / n;
      var maxB = 0.46;

      function xS(v) { return mL + (v / maxB) * pW; }

      var svg = '';

      svg += '<line x1="' + mL + '" y1="' + mT + '" x2="' + mL + '" y2="' + (h - mB) + '" stroke="#D0CEC4" stroke-width="1"/>';

      var ticks = [0, 0.1, 0.2, 0.3, 0.4];
      for (var t = 0; t < ticks.length; t++) {
        var tx = xS(ticks[t]);
        svg += '<line x1="' + tx + '" y1="' + mT + '" x2="' + tx + '" y2="' + (h - mB) + '" stroke="#EDEBE3" stroke-width="0.5"/>';
        svg += '<text x="' + tx + '" y="' + (h - mB + 16) + '" text-anchor="middle" fill="#aaa" font-size="10" font-family="system-ui,sans-serif">' + ticks[t].toFixed(1) + '</text>';
      }
      svg += '<text x="' + (mL + pW / 2) + '" y="' + (h - mB + 34) + '" text-anchor="middle" fill="#888" font-size="11" font-family="system-ui,sans-serif">Стандартизированный коэффициент β*</text>';

      for (var i = 0; i < n; i++) {
        var it = items[i];
        var cy = mT + rowH * i + rowH / 2;
        var endX = xS(it.beta);
        var c = it.sig ? '#4A6B8A' : '#C8C4BA';
        var dr = it.sig ? 7 : 5;
        var fw = it.sig ? '700' : '400';
        var fc = it.sig ? '#333' : '#aaa';

        svg += '<line x1="' + mL + '" y1="' + cy + '" x2="' + endX + '" y2="' + cy + '" stroke="' + c + '" stroke-width="' + (it.sig ? 2 : 1.5) + '"/>';

        svg += '<circle cx="' + endX + '" cy="' + cy + '" r="' + dr + '" fill="' + c + '"/>';

        svg += '<text x="' + (mL - 8) + '" y="' + cy + '" text-anchor="end" dominant-baseline="central" fill="' + fc + '" font-size="13" font-weight="' + fw + '" font-family="system-ui,sans-serif">' + it.code + '</text>';

        svg += '<text x="' + (endX + dr + 8) + '" y="' + cy + '" dominant-baseline="central" fill="' + fc + '" font-size="12" font-family="system-ui,sans-serif">' + it.beta.toFixed(3) + '</text>';

        if (it.sig) {
          svg += '<text x="' + (endX + dr + 52) + '" y="' + cy + '" dominant-baseline="central" fill="#C4924A" font-size="14" font-weight="700">★</text>';
        }
      }

      return Editor.generateHtml('<svg width="' + w + '" height="' + h + '" viewBox="0 0 ' + w + ' ' + h + '">' + svg + '</svg>');
    },
    args: [items]
  })
};
