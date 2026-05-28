var data = [
  {code:'FC',  m:4.165}, {code:'PEOU',m:3.949}, {code:'HM',m:3.823},
  {code:'PU',  m:3.652}, {code:'SI',  m:3.652}, {code:'PV',m:3.280},
  {code:'HAB', m:3.008}
];
var maxVal = 5, levels = 5, n = data.length;

module.exports = {
  render: Editor.wrapFn({
    fn: function(opts, data, maxVal, levels, n) {
      var w = opts.width, h = opts.height;
      var cx = w/2, cy = h/2, R = Math.min(w,h)*0.30;
      var step = 2*Math.PI/n;
      var svg = '';

      for (var l = 1; l <= levels; l++) {
        var r = R/levels*l, pts = '';
        for (var i = 0; i < n; i++) {
          var a = step*i - Math.PI/2;
          pts += (cx+r*Math.cos(a))+','+(cy+r*Math.sin(a))+' ';
        }
        var dash = l < levels ? 'stroke-dasharray="3,3"' : '';
        var sw = l === levels ? 1 : 0.5;
        svg += '<polygon points="'+pts+'" fill="none" stroke="#D0CEC4" stroke-width="'+sw+'" '+dash+'/>';
        svg += '<text x="'+(cx+3)+'" y="'+(cy-r+11)+'" fill="#aaa" font-size="9" font-family="system-ui,sans-serif">'+l+'</text>';
      }

      for (var i = 0; i < n; i++) {
        var a = step*i - Math.PI/2;
        svg += '<line x1="'+cx+'" y1="'+cy+'" x2="'+(cx+R*Math.cos(a))+'" y2="'+(cy+R*Math.sin(a))+'" stroke="#D0CEC4" stroke-width="0.5"/>';
      }

      var dPts = '';
      for (var i = 0; i < n; i++) {
        var a = step*i - Math.PI/2;
        var r = (data[i].m / maxVal) * R;
        dPts += (cx+r*Math.cos(a))+','+(cy+r*Math.sin(a))+' ';
      }
      svg += '<polygon points="'+dPts+'" fill="rgba(74,107,138,0.18)" stroke="#4A6B8A" stroke-width="2"/>';

      for (var i = 0; i < n; i++) {
        var a = step*i - Math.PI/2;
        var r = (data[i].m / maxVal) * R;
        var px = cx+r*Math.cos(a), py = cy+r*Math.sin(a);
        svg += '<circle cx="'+px+'" cy="'+py+'" r="4" fill="#4A6B8A"/>';
        var lr = R + 28;
        var lx = cx+lr*Math.cos(a), ly = cy+lr*Math.sin(a);
        svg += '<text x="'+lx+'" y="'+ly+'" text-anchor="middle" dominant-baseline="middle" fill="#4A6B8A" font-size="13" font-weight="700" font-family="system-ui,sans-serif">'+data[i].code+'</text>';
        svg += '<text x="'+lx+'" y="'+(ly+15)+'" text-anchor="middle" fill="#888" font-size="11" font-family="system-ui,sans-serif">'+data[i].m.toFixed(2)+'</text>';
      }

      var html = '<svg width="'+w+'" height="'+h+'" viewBox="0 0 '+w+' '+h+'" xmlns="http://www.w3.org/2000/svg">'+svg+'</svg>';
      return Editor.generateHtml(html);
    },
    args: [data, maxVal, levels, n]
  })
};
