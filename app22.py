import streamlit as st
import random
from streamlit.components.v1 import html

st.set_page_config("上司から逃げろ!!","🏃")
SIZE=7

if "scene" not in st.session_state: st.session_state.scene="title"
if "day" not in st.session_state: st.session_state.day=1
if "hp" not in st.session_state: st.session_state.hp=3
if "message" not in st.session_state: st.session_state.message=""

def init_day():
    st.session_state.player=[6,0]
    st.session_state.goal=[0,6]
    st.session_state.coffee=[3,3]
    st.session_state.paper=[2,5]
    d=st.session_state.day
    if d==1:
        st.session_state.enemies=[{"icon":"👨‍💼","pos":[0,0],"spd":1,"lines":["ちょっといい？","5分だけ😊"]}]
    elif d==2:
        st.session_state.enemies=[{"icon":"👨‍💼","pos":[0,3],"spd":1,"lines":["急ぎで！","相談ある！"]}]
    elif d==3:
        st.session_state.enemies=[
            {"icon":"👨‍💼","pos":[0,0],"spd":1,"lines":["ちょっといい？"]},
            {"icon":"👨‍💼","pos":[0,3],"spd":1,"lines":["君しか頼めない"]}]
    elif d==4:
        st.session_state.enemies=[
            {"icon":"👨‍💼","pos":[0,0],"spd":1,"lines":["ちょっといい？"]},
            {"icon":"👨‍💼","pos":[0,3],"spd":1,"lines":["資料まだ？"]},
            {"icon":"👴","pos":[3,6],"spd":2,"lines":["会議始めるよ","残業ね"]}]
    else:
        st.session_state.enemies=[
            {"icon":"👨‍💼","pos":[0,0],"spd":1,"lines":["ちょっといい？"]},
            {"icon":"👨‍💼","pos":[0,3],"spd":1,"lines":["資料まだ？"]},
            {"icon":"👴","pos":[3,6],"spd":2,"lines":["会議始めるよ"]},
            {"icon":"🤵","pos":[6,6],"spd":2,"lines":["期待してる😊","休日出勤お願い😊"]}]
if "enemies" not in st.session_state: init_day()

def move_enemy(e):
    for _ in range(e["spd"]):
        ex,ey=e["pos"]; px,py=st.session_state.player
        if ex<px: ex+=1
        elif ex>px: ex-=1
        elif ey<py: ey+=1
        elif ey>py: ey-=1
        e["pos"]=[ex,ey]

def move(dx,dy):
    x,y=st.session_state.player
    st.session_state.player=[max(0,min(6,x+dx)),max(0,min(6,y+dy))]
    if st.session_state.player==st.session_state.coffee:
        st.session_state.coffee=[-1,-1]
    if st.session_state.player==st.session_state.paper:
        st.session_state.message="📄 有給届…却下。"; st.session_state.paper=[-1,-1]
    for e in st.session_state.enemies:
        move_enemy(e)
        if e["pos"]==st.session_state.player:
            st.session_state.hp-=1
            st.session_state.message=random.choice(e["lines"])
            st.session_state.player=[6,0]
            if st.session_state.hp<=0:
                st.session_state.scene="gameover"
            return
    if st.session_state.player==st.session_state.goal:
        if st.session_state.day==5:
            st.session_state.scene="clear"
        else:
            st.session_state.day+=1
            init_day()

if st.session_state.scene=="title":
    st.markdown("<h1 style='text-align:center'>🏃 上司から逃げろ!!</h1><h3 style='text-align:center'>〜5日間の試練〜</h3>",unsafe_allow_html=True)
    st.write("今日も定時で帰れるか…？")
    if st.button("🎮 ゲームスタート",use_container_width=True):
        st.session_state.scene="game"
        st.session_state.hp=3
        st.session_state.day=1
        init_day()
        st.rerun()

elif st.session_state.scene=="game":
    st.title("🏃 上司から逃げろ!!")
    st.write(f"DAY {st.session_state.day}")
    st.write("HP: "+"❤️"*st.session_state.hp+"🤍"*(3-st.session_state.hp))
    if st.session_state.message:
        st.warning(st.session_state.message)

    # 盤面中央寄せ
    left, center, right = st.columns([1,2,1])

    with center:
        for i in range(SIZE):
            row=""
            for j in range(SIZE):
                p=[i,j]
                if p==st.session_state.player:
                    row+="😀 "
                elif any(e["pos"]==p for e in st.session_state.enemies):
                    row+=next(e["icon"] for e in st.session_state.enemies if e["pos"]==p)+" "
                elif p==st.session_state.goal:
                    row+="🚪 "
                elif p==st.session_state.coffee:
                    row+="☕ "
                elif p==st.session_state.paper:
                    row+="📄 "
                else:
                    row+="⬜ "
            st.text(row)
    # 移動ボタン（中央寄せ）
    st.write("")
    _, up, _ = st.columns([3,1,3])
    with up:
        if st.button("⬆️"):
            move(-1,0)
    _, left, down, right, _ = st.columns([2,1,1,1,2])
    with left:
        if st.button("⬅️"):
            move(0,-1)
    with down:
        if st.button("⬇️"):
            move(1,0)
    with right:
        if st.button("➡️"):
            move(0,1)

elif st.session_state.scene=="gameover":
    st.error("💼 GAME OVER")
    if st.button("タイトルへ"):
        st.session_state.scene="title"; st.rerun()

elif st.session_state.scene=="clear":
    st.balloons()
    st.success("🎉 5日間逃げ切った！")
    st.warning("📱 社長『休日出勤お願い😊』")
    if st.button("もう一度遊ぶ"):
        st.session_state.scene="title"; st.rerun()
