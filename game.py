import streamlit as st

st.title("🏰 謎の部屋からの脱出")

# --- 1. ゲームの状態を管理（ここが重要！） ---
if 'has_key' not in st.session_state:
    st.session_state.has_key = False
if 'escaped' not in st.session_state:
    st.session_state.escaped = False

# --- 2. ゲーム画面の表示 ---
if not st.session_state.escaped:
    st.write("あなたは暗い部屋に閉じ込められています。目の前には「古い机」と「鉄の扉」があります。")
    
    col1, col2 = st.columns(2)
    
    with col1:
        if st.button("🪑 机を調べる"):
            if not st.session_state.has_key:
                st.info("机の引き出しから「銀の鍵」を見つけた！")
                st.session_state.has_key = True
            else:
                st.write("机にはもう何もありません。")
                
    with col2:
        if st.button("🚪 扉を調べる"):
            if st.session_state.has_key:
                st.success("鍵を使って扉を開けた！脱出成功です！")
                st.session_state.escaped = True
                st.balloons()
            else:
                st.error("扉は固く閉ざされている。鍵が必要なようだ。")

else:
    st.header("🎉 おめでとうございます！")
    st.write("あなたは無事に部屋から脱出しました。")
    if st.button("もう一度遊ぶ"):
        st.session_state.has_key = False
        st.session_state.escaped = False
        st.rerun()
