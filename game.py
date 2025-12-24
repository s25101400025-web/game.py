import streamlit as st

# ページの設定
st.set_page_config(page_title="脱出ゲーム", page_icon="🚪")

st.title("🏰 謎の部屋からの脱出")

# --- 1. ゲームの状態を管理（セッション状態） ---
if 'has_key' not in st.session_state:
    st.session_state.has_key = False
if 'escaped' not in st.session_state:
    st.session_state.escaped = False

# --- 2. デザイン（お天気アプリで学んだCSS！） ---
st.markdown("""
    <style>
    .stApp {
        background-color: #2c3e50;
        color: white;
    }
    .game-box {
        background-color: #34495e;
        padding: 20px;
        border-radius: 15px;
        border: 2px solid #ecf0f1;
    }
    </style>
    """, unsafe_allow_html=True)

# --- 3. ゲーム画面の表示 ---
if not st.session_state.escaped:
    st.markdown('<div class="game-box">', unsafe_allow_html=True)
    st.write("あなたは暗い部屋に閉じ込められています。目の前には「古い机」と「鉄の扉」があります。")
    st.markdown('</div>', unsafe_allow_html=True)
    
    st.write("") # スペース用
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
    st.header("🎉 クリア！おめでとう！")
    st.write("あなたは無事に部屋から脱出しました。")
    if st.button("もう一度最初から遊ぶ"):
        st.session_state.has_key = False
        st.session_state.escaped = False
        st.rerun()

st.markdown("---")
st.caption("Produced by ののの's Game Studio")
