import time
import streamlit as st
import streamlit.components.v1 as components
from ai_agent import AI2048
from game import Game2048

st.set_page_config(
    page_title="2048 AI Game",
    page_icon="🎮",
    layout="centered"
)


def init_game():
    if "game" not in st.session_state:
        st.session_state.game = Game2048()
    if "ai" not in st.session_state:
        st.session_state.ai = AI2048()
    if "ai_message" not in st.session_state:
        st.session_state.ai_message = ""
    if "auto_play" not in st.session_state:
        st.session_state.auto_play = False
    if "move_count" not in st.session_state:
        st.session_state.move_count = 0


def restart_game():
    st.session_state.game = Game2048()
    st.session_state.ai_message = ""
    st.session_state.auto_play = False
    st.session_state.move_count = 0


def make_move(direction):
    moved = st.session_state.game.move(direction)
    if moved:
        st.session_state.move_count += 1
    return moved


def get_tile_color(value):
    colors = {
        0: ("#cdc1b4", "#cdc1b4"),
        2: ("#eee4da", "#776e65"),
        4: ("#ede0c8", "#776e65"),
        8: ("#f2b179", "#f9f6f2"),
        16: ("#f59563", "#f9f6f2"),
        32: ("#f67c5f", "#f9f6f2"),
        64: ("#f65e3b", "#f9f6f2"),
        128: ("#edcf72", "#f9f6f2"),
        256: ("#edcc61", "#f9f6f2"),
        512: ("#edc850", "#f9f6f2"),
        1024: ("#edc53f", "#f9f6f2"),
        2048: ("#edc22e", "#f9f6f2"),
    }
    return colors.get(value, ("#3c3a32", "#f9f6f2"))


def render_board(board):
    tiles_html = ""

    for row in board:
        for value in row:
            value = int(value)
            bg_color, text_color = get_tile_color(value)
            text = "" if value == 0 else str(value)

            font_size = 30
            if value >= 1000:
                font_size = 20
            elif value >= 100:
                font_size = 24

            tiles_html += f"""
            <div class="tile" style="background:{bg_color}; color:{text_color}; font-size:{font_size}px;">
                {text}
            </div>
            """

    html = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <style>
            body {{
                margin: 0;
                padding: 0;
                background: transparent;
                display: flex;
                justify-content: center;
                align-items: center;
                font-family: Arial, sans-serif;
            }}

            .board {{
                display: grid;
                grid-template-columns: repeat(4, 90px);
                gap: 10px;
                background: #bbada0;
                padding: 12px;
                border-radius: 14px;
                width: max-content;
                box-sizing: border-box;
            }}

            .tile {{
                width: 90px;
                height: 90px;
                border-radius: 10px;
                display: flex;
                align-items: center;
                justify-content: center;
                font-weight: 800;
                box-sizing: border-box;
            }}
        </style>
    </head>
    <body>
        <div class="board">
            {tiles_html}
        </div>
    </body>
    </html>
    """

    components.html(html, height=420, scrolling=False)


init_game()
game = st.session_state.game
ai = st.session_state.ai

st.markdown(
    """
    <h1 style="text-align:center; margin-bottom:0.2rem;">2048 AI Game</h1>
    <p style="text-align:center; color:gray; margin-top:0;">
        Play manually or let the AI take over.
    </p>
    """,
    unsafe_allow_html=True,
)

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown(
        f"""
        <div style="
            background:#f5f1ea;
            padding:16px;
            border-radius:12px;
            text-align:center;
            box-shadow:0 4px 10px rgba(0,0,0,0.08);
        ">
            <div style="font-size:14px; color:#666; font-weight:600;">Score</div>
            <div style="font-size:28px; font-weight:800; color:#222;">{game.score}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

with col2:
    st.markdown(
        f"""
        <div style="
            background:#f5f1ea;
            padding:16px;
            border-radius:12px;
            text-align:center;
            box-shadow:0 4px 10px rgba(0,0,0,0.08);
        ">
            <div style="font-size:14px; color:#666; font-weight:600;">Max Tile</div>
            <div style="font-size:28px; font-weight:800; color:#222;">{game.get_max_tile()}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

with col3:
    st.markdown(
        f"""
        <div style="
            background:#f5f1ea;
            padding:16px;
            border-radius:12px;
            text-align:center;
            box-shadow:0 4px 10px rgba(0,0,0,0.08);
        ">
            <div style="font-size:14px; color:#666; font-weight:600;">Moves</div>
            <div style="font-size:28px; font-weight:800; color:#222;">{st.session_state.move_count}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

st.write("")
render_board(game.board)
st.write("")

top_left, top_mid, top_right = st.columns([1.2, 1, 1.2])
with top_mid:
    if st.button("⬆ Up", use_container_width=True):
        make_move("up")
        st.session_state.ai_message = ""
        st.session_state.auto_play = False
        st.rerun()

left_col, center_col, right_col = st.columns(3)

with left_col:
    if st.button("⬅ Left", use_container_width=True):
        make_move("left")
        st.session_state.ai_message = ""
        st.session_state.auto_play = False
        st.rerun()

with center_col:
    if st.button("🔄 Restart", use_container_width=True):
        restart_game()
        st.rerun()

with right_col:
    if st.button("➡ Right", use_container_width=True):
        make_move("right")
        st.session_state.ai_message = ""
        st.session_state.auto_play = False
        st.rerun()

bottom_left, bottom_mid, bottom_right = st.columns([1.2, 1, 1.2])
with bottom_mid:
    if st.button("⬇ Down", use_container_width=True):
        make_move("down")
        st.session_state.ai_message = ""
        st.session_state.auto_play = False
        st.rerun()

st.write("")

ai_col1, ai_col2, ai_col3, ai_col4 = st.columns(4)

with ai_col1:
    if st.button("🤖 Suggest", use_container_width=True):
        best_move = ai.get_best_move(game)
        st.session_state.ai_message = (
            f"AI suggests: {best_move.upper()}" if best_move else "No valid move available."
        )

with ai_col2:
    if st.button("⚡ 1 Step", use_container_width=True):
        best_move = ai.get_best_move(game)
        if best_move:
            make_move(best_move)
            st.session_state.ai_message = f"AI played: {best_move.upper()}"
            st.rerun()
        else:
            st.session_state.ai_message = "No valid move available."

with ai_col3:
    if st.button("▶ Start AI", use_container_width=True):
        st.session_state.auto_play = True
        st.session_state.ai_message = "AI autoplay started."
        st.rerun()

with ai_col4:
    if st.button("⏸ Stop AI", use_container_width=True):
        st.session_state.auto_play = False
        st.session_state.ai_message = "AI autoplay stopped."

if st.session_state.ai_message:
    st.info(st.session_state.ai_message)

st.write("")

if game.is_game_over():
    st.session_state.auto_play = False
    st.error("Game Over")
    st.info(f"Final Score: {game.score} | Highest Tile: {game.get_max_tile()}")
elif game.get_max_tile() >= 2048:
    st.success("You reached 2048!")

# Autoplay loop via reruns
if st.session_state.auto_play and not game.is_game_over():
    best_move = ai.get_best_move(game)
    if best_move:
        make_move(best_move)
        st.session_state.ai_message = f"AI played: {best_move.upper()}"
        time.sleep(0.15)
        st.rerun()
    else:
        st.session_state.auto_play = False
        st.session_state.ai_message = "AI stopped. No valid move available."