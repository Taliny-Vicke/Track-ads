import os
HERE = os.path.dirname(os.path.abspath(__file__))
import sys
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.colors import HexColor
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, Table, TableStyle,
                                PageBreak, KeepTogether, Flowable, NextPageTemplate, CondPageBreak)
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.utils import ImageReader

FD = os.environ.get('FONTS_DIR', '/usr/share/fonts/truetype/google-fonts/ofl/')
for n, f in [('Fira', 'firasans/FiraSans-Regular.ttf'), ('Fira-Med', 'firasans/FiraSans-Medium.ttf'),
             ('Fira-Semi', 'firasans/FiraSans-SemiBold.ttf'), ('Fira-Bold', 'firasans/FiraSans-Bold.ttf'),
             ('Fira-XB', 'firasans/FiraSans-ExtraBold.ttf'), ('Archivo', 'archivoblack/ArchivoBlack-Regular.ttf')]:
    pdfmetrics.registerFont(TTFont(n, FD + f))
pdfmetrics.registerFontFamily('Fira', normal='Fira', bold='Fira-Bold', italic='Fira', boldItalic='Fira-Bold')

W, H = A4
M = 18 * mm
CW = W - 2 * M
URL = 'https://claude.ai/artifact/81zCAazj7t6GT8qsD6ByFE'
ANN = os.path.join(HERE, 'ann') + '/'
INK = HexColor('#14161f'); MUTE = HexColor('#4a5170'); LINE = HexColor('#dde2f2')
COB = HexColor('#1240e0'); ORANGE = HexColor('#ff4d00')
PAL = {  # cor principal, tinta clara
    'cob': (HexColor('#1240e0'), HexColor('#e8edff')),
    'teal': (HexColor('#0b7f77'), HexColor('#e2f5f3')),
    'mag': (HexColor('#c2185b'), HexColor('#fde7ef')),
    'org': (HexColor('#d9480f'), HexColor('#fff0e6')),
    'vio': (HexColor('#6741d9'), HexColor('#efeafe')),
    'grn': (HexColor('#2b8a3e'), HexColor('#e7f6ea')),
}

body = ParagraphStyle('b', fontName='Fira', fontSize=10.8, leading=15.5, textColor=INK, spaceAfter=6)
lead = ParagraphStyle('lead', parent=body, fontSize=12.5, leading=18, textColor=MUTE, spaceAfter=10)
small = ParagraphStyle('s', parent=body, fontSize=9.2, leading=12.5, textColor=MUTE, spaceAfter=0)
h2 = ParagraphStyle('h2', fontName='Fira-XB', fontSize=15.5, leading=19, textColor=INK, spaceBefore=10, spaceAfter=6)
h3 = ParagraphStyle('h3', fontName='Fira-Bold', fontSize=12, leading=15, textColor=INK, spaceBefore=6, spaceAfter=4)
cell = ParagraphStyle('c', parent=body, fontSize=10, leading=13.5, spaceAfter=0)
cellw = ParagraphStyle('cw', parent=cell, textColor=colors.white)
code = ParagraphStyle('code', fontName='Courier', fontSize=8.6, leading=11.5, textColor=INK)

CHAPTERS = []  # (key, num, title, color)
STATE = {'pages': {}, 'chap': None}


def P(t, s=body): return Paragraph(t, s)


class Anchor(Flowable):
    """Marca de capítulo: bookmark, outline e cor do cabeçalho."""
    def __init__(self, key, title, color, level=0):
        super().__init__(); self.key, self.title, self.color, self.level = key, title, color, level
        self.width = self.height = 0
    def draw(self):
        c = self.canv
        c.bookmarkPage(self.key)
        c.addOutlineEntry(self.title, self.key, level=self.level, closed=False)
        STATE['pages'][self.key] = c.getPageNumber()
        if self.level == 0:
            STATE['chap'] = (self.title, self.color)


class ChapterHead(Flowable):
    def __init__(self, num, title, sub, color, learn):
        super().__init__(); self.num, self.title, self.sub, self.color, self.learn = num, title, sub, color, learn
        self.width = CW
        self.paras = [Paragraph(x, ParagraphStyle('l', parent=body, textColor=colors.white, fontSize=10.5, leading=14.5, spaceAfter=0)) for x in learn]
        self.height = 0
    def wrap(self, aw, ah):
        hs = sum(p.wrap(CW - 70 * mm, 1000)[1] + 3 for p in self.paras)
        self.height = max(62 * mm, 40 * mm + hs)
        return CW, self.height
    def draw(self):
        c = self.canv; col, tint = PAL[self.color]
        c.setFillColor(col); c.roundRect(0, 0, CW, self.height, 14, fill=1, stroke=0)
        # número gigante translúcido
        c.saveState(); c.setFillColor(colors.white); c.setFillAlpha(0.16)
        c.setFont('Archivo', 120); c.drawRightString(CW - 8 * mm, 8 * mm, str(self.num)); c.restoreState()
        c.setFillColor(colors.white); c.setFont('Fira-Semi', 10)
        c.drawString(10 * mm, self.height - 13 * mm, ('CAPÍTULO %d' % self.num if self.num else 'PARA COMEÇAR'))
        c.setFont('Fira-XB', 25); c.drawString(10 * mm, self.height - 24 * mm, self.title)
        c.setFont('Fira', 11.5); c.drawString(10 * mm, self.height - 31 * mm, self.sub)
        y = self.height - 39 * mm
        c.setFont('Fira-Bold', 9.5); c.drawString(10 * mm, y, 'Nesta parte você vai ver:'); y -= 2 * mm
        for p in self.paras:
            w, h = p.wrap(CW - 70 * mm, 1000); y -= h + 1
            c.setFillColor(colors.white); c.circle(12 * mm, y + h - 4.5, 2.2, fill=1, stroke=0)
            p.drawOn(c, 15 * mm, y); y -= 2


class Shot(Flowable):
    """Captura de tela em moldura de navegador, com sombra."""
    def __init__(self, img, width=CW, maxh=150 * mm, caption=None):
        super().__init__(); self.path = ANN + img + '.jpg'; ir = ImageReader(self.path); iw, ih = ir.getSize()
        self.ir = ir; bar = 7 * mm
        w = width; h = w * ih / iw
        if h + bar > maxh: h = maxh - bar; w = h * iw / ih
        self.iw, self.ih, self.bar = w, h, bar; self.width, self.height = width, h + bar + 3
        self.caption = caption
    def draw(self):
        c = self.canv; x = (self.width - self.iw) / 2; bar = self.bar
        c.setFillColor(HexColor('#000000')); c.setFillAlpha(0.10)
        c.roundRect(x + 2.5, -2.5, self.iw, self.ih + bar, 8, fill=1, stroke=0); c.setFillAlpha(1)
        c.setFillColor(HexColor('#eef0f6')); c.setStrokeColor(LINE); c.setLineWidth(0.8)
        c.roundRect(x, 0, self.iw, self.ih + bar, 8, fill=1, stroke=1)
        for i, col in enumerate(['#ff5f57', '#febc2e', '#28c840']):
            c.setFillColor(HexColor(col)); c.circle(x + 5 * mm + i * 4.2 * mm, self.ih + bar / 2, 1.5 * mm, fill=1, stroke=0)
        c.setFillColor(colors.white); c.roundRect(x + 19 * mm, self.ih + 1.6 * mm, min(70 * mm, self.iw - 25 * mm), bar - 3.2 * mm, 3, fill=1, stroke=0)
        c.setFillColor(MUTE); c.setFont('Fira', 6.8); c.drawString(x + 21 * mm, self.ih + 2.9 * mm, 'Rastro: painel de vendas')
        c.drawImage(self.ir, x, 0, self.iw, self.ih)
        c.setStrokeColor(LINE); c.line(x, self.ih, x + self.iw, self.ih)


class Badge(Flowable):
    def __init__(self, n, color=ORANGE, size=6.4 * mm):
        super().__init__(); self.n, self.color, self.size = n, color, size; self.width = self.height = size
    def draw(self):
        c = self.canv; r = self.size / 2
        c.setFillColor(self.color); c.circle(r, r, r, fill=1, stroke=0)
        c.setFillColor(colors.white); c.setFont('Fira-XB', 9.5); c.drawCentredString(r, r - 3.3, str(self.n))


def legend(items, cols=1):
    rows = [[Badge(i + 1), P(t, cell)] for i, t in enumerate(items)]
    if cols == 2 and len(rows) > 2:
        half = (len(rows) + 1) // 2; L, R = rows[:half], rows[half:]
        data = [L[i] + (R[i] if i < len(R) else ['', '']) for i in range(half)]
        t = Table(data, colWidths=[9 * mm, CW / 2 - 11 * mm, 9 * mm, CW / 2 - 11 * mm])
    else:
        t = Table(rows, colWidths=[9 * mm, CW - 9 * mm])
    t.setStyle(TableStyle([('VALIGN', (0, 0), (-1, -1), 'TOP'), ('LEFTPADDING', (0, 0), (-1, -1), 0), ('TOPPADDING', (0, 0), (-1, -1), 3), ('BOTTOMPADDING', (0, 0), (-1, -1), 3)]))
    return t


class Icon(Flowable):
    def __init__(self, kind, color):
        super().__init__(); self.kind, self.color = kind, color; self.width = self.height = 9 * mm
    def draw(self):
        c = self.canv; r = 4.5 * mm
        c.setFillColor(self.color); c.circle(r, r, r, fill=1, stroke=0); c.setFillColor(colors.white)
        c.setStrokeColor(colors.white); c.setLineWidth(2)
        if self.kind == 'dica':  # lâmpada
            c.circle(r, r + 1, 2.3 * mm, fill=0, stroke=1); c.line(r - 1.2 * mm, r - 2.6 * mm, r + 1.2 * mm, r - 2.6 * mm)
        elif self.kind == 'atenção':
            c.setFont('Fira-XB', 15); c.drawCentredString(r, r - 5.3, '!')
        else:  # check
            p = c.beginPath(); p.moveTo(r - 2.2 * mm, r); p.lineTo(r - .5 * mm, r - 1.8 * mm); p.lineTo(r + 2.4 * mm, r + 1.8 * mm); c.drawPath(p, stroke=1, fill=0)


def box(text, kind='dica', width=CW, raw=False):
    col = {'dica': PAL['cob'], 'atenção': PAL['org'], 'exemplo': PAL['grn']}[kind]
    t = Table([[Icon(kind, col[0]), P('<font name="Fira-Bold" color="%s">%s</font><br/>%s' % (col[0].hexval().replace('0x', '#'), kind.capitalize(), text), cell)]],
              colWidths=[13 * mm, width - 13 * mm])
    t.setStyle(TableStyle([('BACKGROUND', (0, 0), (-1, -1), col[1]), ('VALIGN', (0, 0), (-1, -1), 'TOP'),
                           ('LEFTPADDING', (0, 0), (-1, -1), 9), ('RIGHTPADDING', (0, 0), (-1, -1), 10),
                           ('TOPPADDING', (0, 0), (-1, -1), 9), ('BOTTOMPADDING', (0, 0), (-1, -1), 9),
                           ('ROUNDEDCORNERS', [8, 8, 8, 8])]))
    if raw: return t
    return KeepTogether([Spacer(1, 3), t, Spacer(1, 8)])


class Button(Flowable):
    def __init__(self, text, url=None, dest=None, color=COB, width=None):
        super().__init__(); self.text, self.url, self.dest, self.color = text, url, dest, color
        self.width = width or (pdfmetrics.stringWidth(text, 'Fira-Bold', 11) + 16 * mm); self.height = 11 * mm
    def wrap(self, aw, ah): return self.width, self.height
    def draw(self):
        c = self.canv; c.setFillColor(self.color); c.roundRect(0, 0, self.width, self.height, 6, fill=1, stroke=0)
        c.setFillColor(colors.white); c.setFont('Fira-Bold', 11); c.drawCentredString(self.width / 2, 3.9 * mm, self.text)
        r = (0, 0, self.width, self.height)
        if self.url: c.linkURL(self.url, r, relative=1)
        if self.dest: c.linkRect('', self.dest, r, relative=1)


def buttons(*bs):
    t = Table([list(bs)], colWidths=[b.width + 4 * mm for b in bs], hAlign='LEFT')
    t.setStyle(TableStyle([('LEFTPADDING', (0, 0), (-1, -1), 0), ('RIGHTPADDING', (0, 0), (-1, -1), 0)]))
    return t


def codebox(t):
    tb = Table([[Paragraph(t, code)]], colWidths=[CW])
    tb.setStyle(TableStyle([('BACKGROUND', (0, 0), (-1, -1), HexColor('#f1f3fa')), ('BOX', (0, 0), (-1, -1), .6, LINE),
                            ('LEFTPADDING', (0, 0), (-1, -1), 8), ('TOPPADDING', (0, 0), (-1, -1), 6), ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
                            ('ROUNDEDCORNERS', [6, 6, 6, 6])]))
    return KeepTogether([tb, Spacer(1, 8)])


class Check(Flowable):
    """Caixa de seleção interativa (formulário do PDF)."""
    i = 0
    def __init__(self, label, color):
        super().__init__(); self.label, self.color = label, color; self.width, self.height = CW, 10 * mm
        Check.i += 1; self.name = 'passo%d' % Check.i
        self.p = Paragraph(label, ParagraphStyle('ck', parent=cell, fontSize=10.5, leading=14))
    def wrap(self, aw, ah):
        w, h = self.p.wrap(CW - 16 * mm, 1000); self.height = max(12 * mm, h + 6 * mm); return CW, self.height
    def draw(self):
        c = self.canv
        c.setFillColor(PAL[self.color][1]); c.roundRect(0, 0, CW, self.height - 1.5 * mm, 6, fill=1, stroke=0)
        c.acroForm.checkbox(name=self.name, tooltip='Marcar como feito', x=4 * mm, y=(self.height - 1.5 * mm) / 2 - 2.6 * mm,
                            size=5.2 * mm, buttonStyle='check', borderColor=PAL[self.color][0], fillColor=colors.white,
                            textColor=PAL[self.color][0], forceBorder=True, relative=True)
        self.p.drawOn(c, 13 * mm, (self.height - 1.5 * mm - self.p.height) / 2)


def step_label(n, title, color='cob'):
    col = PAL[color][0]
    t = Table([[P('<font name="Fira-XB" color="white">Etapa %d</font>' % n, ParagraphStyle('x', parent=cell, alignment=1)),
                P('<font name="Fira-XB" size="14">%s</font>' % title, cell)]], colWidths=[22 * mm, CW - 22 * mm])
    t.setStyle(TableStyle([('BACKGROUND', (0, 0), (0, 0), col), ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
                           ('ROUNDEDCORNERS', [6, 6, 6, 6]), ('LEFTPADDING', (1, 0), (1, 0), 8), ('TOPPADDING', (0, 0), (-1, -1), 5), ('BOTTOMPADDING', (0, 0), (-1, -1), 5)]))
    return t


# ---------------- páginas ----------------
def cover(c, doc):
    c.saveState()
    c.setFillColor(COB); c.rect(0, 0, W, H, fill=1, stroke=0)
    # faixas decorativas
    for i, (col, a) in enumerate([('#5b7bff', .55), ('#ff4d00', .9), ('#35b8aa', .8)]):
        c.setFillColor(HexColor(col)); c.setFillAlpha(a)
        c.circle(W - 25 * mm + i * 4 * mm, H - 30 * mm - i * 20 * mm, (40 - i * 10) * mm, fill=1, stroke=0)
    c.setFillAlpha(1)
    # logo
    c.setFillColor(colors.white); c.roundRect(M, H - 32 * mm, 12 * mm, 12 * mm, 3 * mm, fill=1, stroke=0)
    c.setStrokeColor(COB); c.setLineWidth(2.6); c.setLineCap(1); c.setLineJoin(1)
    p = c.beginPath(); p.moveTo(M + 2.8 * mm, H - 28 * mm); p.lineTo(M + 5.2 * mm, H - 25 * mm); p.lineTo(M + 7.2 * mm, H - 26.4 * mm); p.lineTo(M + 9.4 * mm, H - 22.6 * mm); c.drawPath(p, stroke=1, fill=0)
    c.setFillColor(colors.white); c.setFont('Fira-XB', 18); c.drawString(M + 15 * mm, H - 28.5 * mm, 'Rastro')
    c.setFont('Archivo', 46); c.drawString(M, H - 62 * mm, 'Guia do'); c.drawString(M, H - 80 * mm, 'Rastro')
    c.setFont('Fira-Med', 15); c.setFillColor(HexColor('#dfe6ff'))
    c.drawString(M, H - 93 * mm, 'Seu primeiro passo para saber quais anúncios'); c.drawString(M, H - 100 * mm, 'dão lucro. Com imagens de cada tela.')
    # print do painel inclinado
    ir = ImageReader(os.path.join(HERE, 'shots', 'cover.jpg')); iw, ih = ir.getSize(); w = 172 * mm; h = w * ih / iw
    c.translate(W / 2 + 22 * mm, 42 * mm); c.rotate(-5)
    c.setFillColor(HexColor('#000000')); c.setFillAlpha(.28); c.roundRect(-w / 2 + 4, -4, w, h + 7 * mm, 8, fill=1, stroke=0); c.setFillAlpha(1)
    c.setFillColor(HexColor('#eef0f6')); c.roundRect(-w / 2, 0, w, h + 7 * mm, 8, fill=1, stroke=0)
    for i, col in enumerate(['#ff5f57', '#febc2e', '#28c840']):
        c.setFillColor(HexColor(col)); c.circle(-w / 2 + 5 * mm + i * 4.2 * mm, h + 3.5 * mm, 1.5 * mm, fill=1, stroke=0)
    c.drawImage(ir, -w / 2, 0, w, h)
    c.restoreState()
    # selos
    c.saveState()
    tags = [('Para iniciantes', '#ff4d00'), ('Passo a passo', '#0b7f77'), ('Clique para navegar', '#6741d9')]
    x = M
    for t, col in tags:
        tw = pdfmetrics.stringWidth(t, 'Fira-Bold', 10.5) + 10 * mm
        c.setFillColor(HexColor(col)); c.roundRect(x, H - 118 * mm, tw, 9 * mm, 4.5 * mm, fill=1, stroke=0)
        c.setFillColor(colors.white); c.setFont('Fira-Bold', 10.5); c.drawCentredString(x + tw / 2, H - 115 * mm, t); x += tw + 3 * mm
    c.setFillColor(colors.white); c.setFont('Fira', 9); c.drawString(M, 14 * mm, 'Versão de novembro de 2026  •  Dados de exemplo nas imagens')
    c.linkURL(URL, (M, 10 * mm, M + 90 * mm, 20 * mm))
    c.restoreState()


def page(c, doc):
    c.saveState()
    title, color = STATE['chap'] or ('Guia do Rastro', 'cob')
    col, tint = PAL[color]
    c.setFillColor(col); c.rect(0, H - 4 * mm, W, 4 * mm, fill=1, stroke=0)
    c.setFillColor(MUTE); c.setFont('Fira-Semi', 8.5); c.drawString(M, H - 11 * mm, 'GUIA DO RASTRO')
    c.setFillColor(col); c.drawString(M + 30 * mm, H - 11 * mm, title.upper())
    # links do topo
    for label, x, dest, url in [('Sumário', W - M - 48 * mm, 'sumario', None), ('Abrir o painel', W - M - 28 * mm, None, URL)]:
        tw = pdfmetrics.stringWidth(label, 'Fira-Bold', 8.5) + 5 * mm
        c.setFillColor(tint); c.roundRect(x, H - 13 * mm, tw, 6 * mm, 3 * mm, fill=1, stroke=0)
        c.setFillColor(col); c.setFont('Fira-Bold', 8.5); c.drawString(x + 2.5 * mm, H - 11 * mm, label)
        if dest: c.linkRect('', dest, (x, H - 13 * mm, x + tw, H - 7 * mm))
        if url: c.linkURL(url, (x, H - 13 * mm, x + tw, H - 7 * mm))
    c.setFillColor(col); c.circle(W / 2, 11 * mm, 4 * mm, fill=1, stroke=0)
    c.setFillColor(colors.white); c.setFont('Fira-Bold', 8.5); c.drawCentredString(W / 2, 9.9 * mm, str(doc.page))
    c.restoreState()


def chapter(key, num, title, sub, color, learn):
    CHAPTERS.append((key, num, title, color, sub))
    return [Anchor(key, (('%s. ' % num) if num else '') + title, color), ChapterHead(num, title, sub, color, learn), Spacer(1, 8)]


def sub(key, title, chap_title):
    return [Anchor(key, title, None, level=1), P(title, h2)]


class TocTile(Flowable):
    def __init__(self, key, num, title, sub, color):
        super().__init__(); self.key, self.num, self.title, self.sub, self.color = key, num, title, sub, color
        self.width, self.height = CW / 2 - 3 * mm, 19 * mm
    def draw(self):
        c = self.canv; col, tint = PAL[self.color]
        c.setFillColor(tint); c.roundRect(0, 0, self.width, self.height, 8, fill=1, stroke=0)
        c.setFillColor(col); c.roundRect(0, 0, 15 * mm, self.height, 8, fill=1, stroke=0); c.rect(8 * mm, 0, 7 * mm, self.height, fill=1, stroke=0)
        c.setFillColor(colors.white); c.setFont('Archivo', 17); c.drawCentredString(7.5 * mm, self.height / 2 - 3, str(self.num))
        c.setFillColor(INK); c.setFont('Fira-Bold', 11.5); c.drawString(19 * mm, self.height - 7.5 * mm, self.title)
        c.setFillColor(MUTE); c.setFont('Fira', 8.6)
        s = self.sub
        while pdfmetrics.stringWidth(s, 'Fira', 8.6) > self.width - 34 * mm: s = s[:-2]
        c.drawString(19 * mm, self.height - 12.5 * mm, s + ('…' if s != self.sub else ''))
        pg = STATE['pages'].get(self.key)
        if pg:
            c.setFillColor(col); c.setFont('Fira-XB', 11); c.drawRightString(self.width - 5 * mm, self.height / 2 - 3.5, 'p. %d' % pg)
        c.linkRect('', self.key, (0, 0, self.width, self.height), relative=1)


def glossary_grid(items):
    keys = list(PAL.keys()); cards = []
    for i, (t, d) in enumerate(items):
        col, tint = PAL[keys[i % len(keys)]]
        inner = Table([[P('<font name="Fira-XB" color="%s" size="12">%s</font>' % (col.hexval().replace('0x', '#'), t), cell)], [P(d, cell)]], colWidths=[CW / 2 - 6 * mm])
        inner.setStyle(TableStyle([('BACKGROUND', (0, 0), (-1, -1), tint), ('LEFTPADDING', (0, 0), (-1, -1), 8), ('RIGHTPADDING', (0, 0), (-1, -1), 8),
                                   ('TOPPADDING', (0, 0), (0, 0), 7), ('BOTTOMPADDING', (0, -1), (-1, -1), 8), ('LINEBEFORE', (0, 0), (0, -1), 3, col),
                                   ('ROUNDEDCORNERS', [6, 6, 6, 6])]))
        cards.append(inner)
    rows = [cards[i:i + 2] + ([''] if len(cards[i:i + 2]) == 1 else []) for i in range(0, len(cards), 2)]
    t = Table(rows, colWidths=[CW / 2, CW / 2])
    t.setStyle(TableStyle([('VALIGN', (0, 0), (-1, -1), 'TOP'), ('LEFTPADDING', (0, 0), (-1, -1), 0), ('RIGHTPADDING', (0, 0), (-1, -1), 6), ('BOTTOMPADDING', (0, 0), (-1, -1), 6)]))
    return t


def faq(items):
    out = []
    keys = ['mag', 'org', 'cob', 'teal', 'vio', 'grn']
    for i, (q, a) in enumerate(items):
        col, tint = PAL[keys[i % len(keys)]]
        t = Table([[P('<font name="Fira-Bold" color="white">%s</font>' % q, cell)], [P(a, cell)]], colWidths=[CW])
        t.setStyle(TableStyle([('BACKGROUND', (0, 0), (-1, 0), col), ('BACKGROUND', (0, 1), (-1, 1), tint), ('LEFTPADDING', (0, 0), (-1, -1), 9),
                               ('TOPPADDING', (0, 0), (-1, -1), 6), ('BOTTOMPADDING', (0, 0), (-1, -1), 7), ('ROUNDEDCORNERS', [6, 6, 6, 6])]))
        out += [KeepTogether([t]), Spacer(1, 6)]
    return out


def flow3(items):
    """Linha de etapas com setas, colorida."""
    keys = ['cob', 'teal', 'mag', 'org', 'vio']
    cells = []
    for i, (t, d) in enumerate(items):
        col, tint = PAL[keys[i % 5]]
        cells.append(P('<font name="Archivo" size="16" color="%s">%d</font><br/><font name="Fira-Bold">%s</font><br/><font size="8.8" color="#4a5170">%s</font>' % (col.hexval().replace('0x', '#'), i + 1, t, d), ParagraphStyle('f', parent=cell, leading=13)))
    n = len(cells); cw = CW / n
    t = Table([cells], colWidths=[cw] * n)
    st = [('VALIGN', (0, 0), (-1, -1), 'TOP'), ('LEFTPADDING', (0, 0), (-1, -1), 7), ('RIGHTPADDING', (0, 0), (-1, -1), 5), ('TOPPADDING', (0, 0), (-1, -1), 7), ('BOTTOMPADDING', (0, 0), (-1, -1), 8)]
    for i in range(n): st.append(('BACKGROUND', (i, 0), (i, 0), PAL[keys[i % 5]][1])); st.append(('LINEABOVE', (i, 0), (i, 0), 3, PAL[keys[i % 5]][0]))
    t.setStyle(TableStyle(st + [('LINEAFTER', (0, 0), (-2, 0), 2, colors.white)]))
    return t
