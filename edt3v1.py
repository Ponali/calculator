semester=0

class Sport:
  id=0
  col=(51,153,153)
  title="EPS/Sport"
class French:
  id=1
  col=(255,102,204)
  title="Francais"
class ClassLife:
  id=2
  col=(255,204,254)
  title="Vie de Classe / Francais"
class History:
  id=3
  col=(0,50,255)
  title="Histoire-Geo"
class English:
  id=4
  col=(255,51,0)
  title="English"
class German:
  id=5
  col=(255,153,0)
  title="Deutsch"
  def __init__(s,wher):
    s.desc=wher
class Techno:
  id=6
  col=(152,204,0)
  title="Technologie"
class Music:
  id=7
  col=(255,0,153)
  title="Musique"
class Permanence:
  id=8
  col=(0,153,0)
  title="Permanence"
class Biology:
  id=9
  col=(0,204,50)
  title="SVT"
class Maths:
  id=10
  col=(254,255,50)
  title="Mathematiques"
class Physics:
  id=11
  col=(204,204,50)
  title="Physique-Chimie"
class Art:
  id=12
  col=(255,204,254)
  title="Arts Plastiques"

edt={
"stime":[
   8*60+40,
   9*60+35,
  10*60+45,
  11*60+40,
  13*60+45,
  14*60+35,
  15*60+40
],
"etime":[
   9*60+35,
  10*60+30,
  11*60+40,
  12*60+30,
  14*60+35,
  15*60+30,
  16*60+40
],
"lunch":[
  13*60+00,
  12*60+10,
  None,
  11*60+40,
  None
],
"weeks":2,
"lst":[
  [
    Sport(),
    Sport(),
    ClassLife(),
    ClassLife(),
    History(),
    English(),
    German("3R")
  ],
  [
    French(),
    English(),
    Techno(),
    None,
    Music(),
    History(),
    [Permanence(),Biology()]
  ],
  [
    German("4V"),
    Biology(),
    Maths(),
    None,
    None,
    None,
    None
  ],
  [
    French(),
    English(),
    [History(),Physics()],
    None,
    History(),
    German("4P"),
    Maths()
  ],
  [
    Maths(),
    French(),
    [Sport(),Art(),Art()][semester],
    [Sport(),Art(),Art()][semester],
    Physics(),
    Maths(),
    [Permanence(),Techno()]
  ]
]}