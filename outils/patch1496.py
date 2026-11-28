import sys,json
src=open(sys.argv[1],encoding='utf-8').read(); pairs=[]
def rep(a,c):
    global src; assert src.count(a)==1,(a[:70],src.count(a)); src=src.replace(a,c); pairs.append({"old_text":a,"new_text":c})
rep('voicing:"0-7-6-7-7-8",scale:"E:melodicMinor:4"','voicing:"0-x-6-7-7-8",scale:"E:melodicMinor:4"')
rep('voicing:"8-x-9-7-7-7",scale:"C:3"','voicing:"x-x-10-7-7-7",scale:"C:3"')
rep('voicing:"7-9-7-7-7-8",scale:"B:melodicMinor:1"','voicing:"x-x-7-7-7-8",scale:"B:melodicMinor:1"')
rep("Sur le Mi 9 b13, le petit doigt pose la case 8 sur la corde de Mi aiguë : le Si monte à Do, la b6, la signature hindoue. Do maj9#11 : un barré case 7 sur les trois cordes aiguës, le Do case 8 sur la grosse corde, le Si case 9 sur la corde de Ré.",
    "Mi 9 b13 : on lâche la corde de La, et les doigts font un escalier : index case 6 sur la corde de Ré, majeur case 7 sur la corde de Sol, annulaire case 7 sur la corde de Si (le Fa#), petit doigt case 8 sur la corde de Mi aiguë : le Si monte à Do, la b6, la signature hindoue. Do maj9#11 : un petit barré de l'index case 7 sur les trois cordes aiguës, le petit doigt case 10 sur la corde de Ré ; la basse joue le Do.")
rep("Si m7 b9 : le barré de Si m7 case 7, le majeur ajoute le Do case 8 en haut.",
    "Si m7 b9 : l'index barre la case 7 sur les cordes de Ré, Sol et Si, le majeur pose le Do case 8 en haut ; la basse joue le Si.")
open(sys.argv[2],'w',encoding='utf-8').write(src); json.dump(pairs,open('e1496.json','w'),ensure_ascii=False)
