var items = [
  {code:'BI',  rho:1.000, label:''},
  {code:'PU',  rho:0.584, label:'Полезность'},
  {code:'HAB', rho:0.434, label:'Привычка'},
  {code:'HM',  rho:0.306, label:'Удовольствие'},
  {code:'SI',  rho:0.297, label:'Соц. влияние'},
  {code:'PEOU',rho:0.296, label:'Легкость'},
  {code:'PV',  rho:0.194, label:'Цена'},
  {code:'FC',  rho:0.092, label:'Условия'}
];

module.exports = {
  render: Editor.wrapFn({
    fn: function(opts, items) {
      var w = opts.width, h = opts.height;
      var cy = h * 0.42;
      var maxR = Math.min(h * 0.32, w * 0.09);
      var minR = Math.max(maxR * 0.25, 12);
      var gap = 3;

      function getColor(rho, isBI) {
        if (isBI) return '#1E3A50';
        if (rho >= 0.4) return '#2C4A5E';
        if (rho >= 0.25) return '#4A6B8A';
        return '#8FAABE';
      }

      var radii = [];
      for (var i = 0; i < items.length; i++) {
        radii.push(items[i].code === 'BI' ? maxR : minR + (maxR - minR) * items[i].rho);
      }

      var totalW = 0;
      for (var i = 0; i < radii.length; i++) {
        totalW += radii[i] * 2;
        if (i < radii.length - 1) totalW += gap;
      }

      var startX = (w - totalW) / 2;
      var centers = [];
      var curX = startX;
      for (var i = 0; i < radii.length; i++) {
        curX += radii[i];
        centers.push(curX);
        curX += radii[i] + gap;
      }

      var svg = '';
      svg += '<line x1="' + centers[0] + '" y1="' + cy + '" x2="' + centers[centers.length - 1] + '" y2="' + cy + '" stroke="#B0ADA3" stroke-width="1.5"/>';

      for (var i = 0; i < items.length; i++) {
        var it = items[i];
        var x = centers[i], r = radii[i];
        var isBI = it.code === 'BI';
        var fill = getColor(it.rho, isBI);
        var fsCode = r > 24 ? 15 : (r > 18 ? 13 : 11);
        var fsRho = r > 24 ? 13 : (r > 18 ? 11 : 9);

        svg += '<circle cx="' + x + '" cy="' + cy + '" r="' + r + '" fill="' + fill + '" stroke="#fff" stroke-width="2"/>';

        if (isBI) {
          svg += '<text x="' + x + '" y="' + cy + '" text-anchor="middle" dominant-baseline="central" fill="#fff" font-size="' + fsCode + '" font-weight="700" font-family="system-ui,sans-serif">' + it.code + '</text>';
        } else {
          svg += '<text x="' + x + '" y="' + (cy - fsRho * 0.4) + '" text-anchor="middle" dominant-baseline="central" fill="#fff" font-size="' + fsCode + '" font-weight="700" font-family="system-ui,sans-serif">' + it.code + '</text>';
          svg += '<text x="' + x + '" y="' + (cy + fsCode * 0.55) + '" text-anchor="middle" dominant-baseline="central" fill="#ddd" font-size="' + fsRho + '" font-family="system-ui,sans-serif">' + it.rho.toFixed(2) + '</text>';
        }

        if (it.label) {
          svg += '<text x="' + x + '" y="' + (cy + r + 16) + '" text-anchor="middle" fill="#888" font-size="10" font-family="system-ui,sans-serif">' + it.label + '</text>';
        }
      }

      return Editor.generateHtml('<svg width="' + w + '" height="' + h + '" viewBox="0 0 ' + w + ' ' + h + '">' + svg + '</svg>');
    },
    args: [items]
  })
};
