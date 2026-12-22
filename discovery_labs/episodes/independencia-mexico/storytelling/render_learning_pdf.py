from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import Paragraph
from reportlab.lib.styles import ParagraphStyle
from pathlib import Path
import json
import argparse
import os
from xml.sax.saxutils import escape
W,H=430,660
parser=argparse.ArgumentParser(description='PDF personal de aprendizaje; no forma parte de los artefactos científicos.')
parser.add_argument('--output',type=Path,required=True)
parser.add_argument('--fonts',type=Path,default=Path('/usr/share/fonts/truetype/dejavu'))
args=parser.parse_args()
fontpath=str(args.fonts)+os.sep
ROOT=Path(__file__).resolve().parent
pdfmetrics.registerFont(TTFont('DV',fontpath+'DejaVuSans.ttf'))
pdfmetrics.registerFont(TTFont('DVB',fontpath+'DejaVuSans-Bold.ttf'))
pdfmetrics.registerFontFamily('DV',normal='DV',bold='DVB',italic='DV',boldItalic='DVB')
INK='#222B31'; ACC='#0B6D64'; MUT='#53636B'; PAPER='#FAF8F2'; GOLD='#B98D47'
styles={
 'body':ParagraphStyle('body',fontName='DV',fontSize=11,leading=16,textColor=HexColor(INK),spaceAfter=8),
 'small':ParagraphStyle('small',fontName='DV',fontSize=9.1,leading=13,textColor=HexColor(MUT)),
 'head':ParagraphStyle('head',fontName='DVB',fontSize=23,leading=27,textColor=HexColor(INK)),
 'sub':ParagraphStyle('sub',fontName='DVB',fontSize=12,leading=17,textColor=HexColor(ACC)),
}
out=args.output.resolve()
out.parent.mkdir(parents=True,exist_ok=True)
c=canvas.Canvas(str(out),pagesize=(W,H))
c.setTitle('Sentimientos de la Nación · Aprendizaje del presentador')
c.setAuthor('AI Discovery Labs')
page=0;y=0
def start(title,subtitle):
 global page,y
 page+=1;c.setFillColor(HexColor(PAPER));c.rect(0,0,W,H,fill=1,stroke=0)
 c.setFillColor(HexColor(ACC));c.rect(0,H-15,W,15,fill=1,stroke=0)
 c.setFillColor(HexColor(MUT));c.setFont('DVB',9);c.drawString(29,H-35,'AI DISCOVERY LABS   /   APRENDIZAJE 01')
 c.setFillColor(HexColor(GOLD));c.rect(29,H-49,48,2,fill=1,stroke=0)
 y=H-65
 p(title,'head');p(subtitle,'small',13)
def p(txt,st='body',gap=8):
 global y
 q=Paragraph(txt,styles[st]);_,h=q.wrap(W-58,600)
 if y-h<40:raise RuntimeError(f'Page {page}: {txt[:60]} overflows at {y-h}')
 q.drawOn(c,29,y-h);y-=h+gap
def foot():
 c.setStrokeColor(HexColor('#D8D5CC'));c.line(29,36,W-29,36)
 c.setFillColor(HexColor(MUT));c.setFont('DV',8);c.drawString(29,21,'Corte: 21 dic 2026 · sin resultados científicos');c.drawRightString(W-29,21,str(page));c.showPage()
def link(label,url):return f'<link href="{escape(url)}" color="{ACC}"><u>{escape(label)}</u></link>'
sources={x['id']:x['url'] for x in json.loads((ROOT/'ronda_inicial.json').read_text())['fuentes']}
def ref(i,label):return link(label,sources[i])
start('Un país que todavía no existía','Sentimientos de la Nación · José María Morelos · 1813')
p('Antes de que existiera el Estado independiente, había personas escribiendo sus reglas. Morelos, sacerdote de Carácuaro y dirigente insurgente, convocó al Congreso de Anáhuac. Su secretario leyó los Sentimientos el 14 de septiembre de 1813.')
p('Al día siguiente le confiaron la responsabilidad ejecutiva y el mando de Generalísimo. En su proclama posterior recordó que había querido llamarse servidor de la patria: su renuncia al nombramiento no fue aceptada. ¿Cómo construir instituciones capaces de limitar el poder cuando se acababa de recibir tanto?')
p('Tres personajes, tres papeles','sub')
p('<b>Hidalgo:</b> inició la insurgencia y propuso aliviar tributos y abolir la esclavitud. <b>Rayón:</b> organizó la Junta de Zitácuaro y formuló Elementos Constitucionales. <b>Morelos:</b> discutió el proyecto de Rayón y convocó un Congreso.')
p('Contexto: la crisis de la monarquía española de 1808 dejó en disputa la legitimidad política. No todos los insurgentes defendían el mismo diseño.')
p('Fuentes: '+ref('F9','INEHRM, introducción')+' · '+ref('F10','INAH, catálogo pp. 51 y 55')+' · '+ref('F4','carta Morelos–Rayón'), 'small')
foot()
start('Una historia de documentos','Cronología de lectura, no genealogía demostrada')
for year,detail in [('1810','Bandos de Hidalgo y plan de gobierno: organizar la insurgencia y transformar cargas coloniales.'),('1812','Cádiz, Elementos Constitucionales de Rayón y advertencias de Morelos.'),('1813','Sentimientos y declaración de independencia de la América Septentrional.'),('1814','Decreto constitucional de Apatzingán: reglas institucionales y derechos.'),('1815–20','Muerte de Morelos, resistencias y retorno del constitucionalismo en España.'),('1821','Plan de Iguala, Tratados de Córdoba y acta del Imperio Mexicano.')]:
 p(f'<b>{year}</b> · {detail}',gap=10)
p('Retrato de época y arte posterior: '+link('Estampas de México, p. 41','https://www.inehrm.gob.mx/work/models/inehrm/Resource/493/1/images/Estampas_de_Mexico.pdf#page=40')+'. Consulta: '+ref('F8','Plan de Iguala, impreso de LOC')+'. No reproducimos imágenes sin revisar sus derechos.','small')
foot()
start('El manuscrito y las cervezas','Dos anécdotas documentadas + actualidad')
p('Una antología del INEHRM reconstruye el viaje del manuscrito: sufrió modificaciones, fue confiscado, se copiaron sus páginas y el original desapareció del registro conocido durante décadas. En 1965 se reconoció entre documentos del llamado Manuscrito Cárdenas.')
p('Otra versión firmada aparece en una paleografía de la UAM. Su editor recuerda haber recibido una fotocopia de Ernesto Lemoine entre conversaciones y cervezas; admite que no recuerda su procedencia. Una fuente con límites explícitos vale más que una certeza inventada.')
p('El legado sigue vivo','sub')
p('En agosto de 2026 una nota local reportó que se propuso al expresidente López Obrador para la presea Sentimientos de la Nación y que se descartó, según un legislador. El Congreso guerrerense eligió al artista Bernardo Rosendo Ponce y confirmó su entrega el 13 de septiembre. Es una disputa por una condecoración actual, no por la autenticidad de los Sentimientos.')
p('Fuentes: '+ref('F9','INEHRM, pp. 30–31')+' · '+ref('F2b','UAM, nota 18')+' · '+link('En Primer Plano, 29 ago','https://enprimerplano.com.mx/amlo-queda-descartado-para-ser-el-recipiendario-de-la-presea-sentimientos-de-la-nacion-joaquin-badillo/')+' · '+link('Congreso, ceremonia 13 sep','https://congresogro.gob.mx/inicio/en-aniversario-213-del-primer-congreso-de-anahuacllama-el-congreso-a-seguir-honrando-el-legado-de-libertad-y-dignidad-de-morelos/'),'small')
foot()
start('¿Qué datos tenemos?','La diferencia entre una ficha y un documento leído')
for label,value in [('DOCUMENTOS CATALOGADOS','24'),('PERIODO','1810–1821'),('ORIGINALES DESCARGADOS','0')]:
 c.setFillColor(HexColor('#E5EDE6'));c.roundRect(29,y-43,W-58,43,5,fill=1,stroke=0)
 c.setFillColor(HexColor(MUT));c.setFont('DVB',8);c.drawString(41,y-14,label)
 c.setFillColor(HexColor(ACC));c.setFont('DVB',19);c.drawString(41,y-35,value)
 y-=49
p('El catálogo registra documento, autor, fecha, género, perspectiva y localizador. Predominan fichas insurgentes (17 de 24); solo una está etiquetada como realista. No constituye una muestra representativa de la sociedad.')
p('Acceso focal: dos transcripciones completas identificables, no imagen original cotejada. Artículos y versiones son unidades distintas. Podemos contrastar propuestas y formas de expresión, pero no demostrar cómo se aplicaron ni medir la opinión de la población.')
p(ref('C','Manifiesto fijado')+' · '+ref('F1','Memoria Política, Lemoine 1965')+' · '+ref('F2','UAM, paleografía de la versión original'),'small')
foot()
start('Palabras que abren puertas','Selección del inventario amplio de lenguaje, no citas extensas')
for term,definition in [('Soberanía','Origen y ejercicio del poder político; no confundir los dos.'),('Vocal','Integrante de un cuerpo colegiado.'),('Congrua','Dotación suficiente para mantenerse.'),('Obvenciones','Pagos vinculados a servicios eclesiásticos.'),('Jornal','Paga de una jornada.'),('Pechos','Cargas o gravámenes.'),('Alcabala','Gravamen histórico sobre transacciones, no IVA moderno.'),('Estanco','Monopolio o ramo de renta reservado.'),('Castas','Clasificaciones coloniales jerarquizadas.'),('Carta de naturaleza','Reconocimiento de ciudadanía bajo condiciones.'),('Juicio de residencia','Revisión de la actuación de un funcionario.')]:
 p(f'<b>{term}</b> · {definition}',gap=4)
p('Localizadores: '+ref('F1','Sentimientos, §§3–22')+' · '+ref('F7','Apatzingán, arts. 14 y 224–226')+'. El inventario completo está versionado en el PR.', 'small',5)
foot();c.save();print(out)
