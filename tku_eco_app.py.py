import streamlit as st
import pandas as pd
import numpy as np
import time
import os
from datetime import datetime

# ==========================================
#  1. 核心設定 & 視覺風格
# ==========================================
st.set_page_config(page_title="淡江大學環境平台", page_icon="🌿", layout="wide")

# 定義資料庫檔案名稱
DB_FILE = 'tku_reports.csv'

# 淡江地標庫
TKU_LOCATIONS = {
    "📍 自動偵測 (模擬)": {"lat": 25.1732, "lon": 121.4470},
    "🏛️ 商管大樓 (B)": {"lat": 25.1735, "lon": 121.4475},
    "📚 覺生紀念圖書館": {"lat": 25.1740, "lon": 121.4482},
    "🚢 海事博物館": {"lat": 25.1728, "lon": 121.4465},
    "🧪 工學大樓 (E)": {"lat": 25.1745, "lon": 121.4490},
    "🏃 此刻操場": {"lat": 25.1750, "lon": 121.4460},
    "🍜 大學城入口": {"lat": 25.1720, "lon": 121.4455},
}

# CSS 優化
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Noto+Sans+TC:wght@300;500;700&family=Playfair+Display:wght@600&display=swap');
    .stApp { background: linear-gradient(135deg, #e0eadf 0%, #eff7f0 50%, #f7f9f8 100%); background-attachment: fixed; }
    html, body, [class*="css"] { font-family: 'Noto Sans TC', sans-serif; color: #2c3e50; }
    h1, h2, h3 { font-family: 'Playfair Display', serif; color: #1B4D3E !important; }
    .glass-card { background-color: rgba(255, 255, 255, 0.95); padding: 25px; border-radius: 16px; box-shadow: 0 4px 20px rgba(0,0,0,0.06); margin-bottom: 20px; border: 1px solid rgba(255,255,255,0.6); }
    .hero-box { background: linear-gradient(rgba(27, 77, 62, 0.85), rgba(27, 77, 62, 0.7)), url('https://images.unsplash.com/photo-1501854140884-074bf64ca040?ixlib=rb-1.2.1&auto=format&fit=crop&w=1950&q=80'); background-size: cover; padding: 3rem; border-radius: 20px; color: white !important; text-align: center; margin-bottom: 30px; }
    .stButton > button { border-radius: 50px; background: linear-gradient(90deg, #1B4D3E 0%, #2E7D32 100%); color: white !important; font-weight: bold; }
    div[data-testid="stMetricValue"] { color: #1B4D3E !important; }
</style>
""", unsafe_allow_html=True)

# ==========================================
#  2. 資料庫功能 (解決永久儲存問題)
# ==========================================
def load_data():
    if os.path.exists(DB_FILE):
        return pd.read_csv(DB_FILE)
    else:
        # 建立預設資料
        default_data = pd.DataFrame([
            {"lat": 25.1735, "lon": 121.4475, "desc": "商管大樓旁積水", "type": "環境髒亂", "time": "2023-10-24 10:00", "status": "待處理"},
            {"lat": 25.1740, "lon": 121.4480, "desc": "小小麥垃圾桶滿溢", "type": "一般垃圾", "time": "2023-10-24 11:30", "status": "已完成"}
        ])
        default_data.to_csv(DB_FILE, index=False)
        return default_data

def save_report(new_data):
    df = load_data()
    df = pd.concat([df, pd.DataFrame([new_data])], ignore_index=True)
    df.to_csv(DB_FILE, index=False)
    return df

# 初始化資料
if 'df_reports' not in st.session_state:
    st.session_state.df_reports = load_data()

if 'page' not in st.session_state: st.session_state.page = 'home'

# ==========================================
#  3. AI 核心邏輯 (可切換真實/模擬)
# ==========================================
def ai_analyze_image(image, description):
    """
    這裡預留了串接真實 AI (OpenAI GPT-4) 的位置。
    目前使用「增強型規則」來模擬精確建議。
    """
    with st.spinner('🔍 AI 視覺神經網絡分析中...'):
        time.sleep(2) # 模擬運算
    
    # --- 真實 AI 串接區 (未來若有 API Key 可打開) ---
    # response = openai.ChatCompletion.create(...)
    # return response.choices[0].message.content
    # -------------------------------------------

    desc_key = description.lower()
    
    if any(k in desc_key for k in ["瓶", "罐", "寶特", "飲料"]):
        return "♻️ 可回收資源 (PET/Can)", "偵測到瓶罐類容器。建議移除瓶蓋與膠膜，踩扁後投入資源回收桶，可減少 60% 體積。"
    elif any(k in desc_key for k in ["紙", "箱", "書", "報"]):
        return "📄 紙類資源 (Paper)", "偵測到紙類廢棄物。請確認未沾染油漬，將紙箱攤平後堆疊，以利後續回收作業。"
    elif any(k in desc_key for k in ["便當", "廚餘", "吃", "骨頭"]):
        return "🍱 一般垃圾/廚餘", "偵測到餐盒或食物殘渣。請務必將廚餘倒入專用桶，紙餐盒若過油請丟入一般垃圾。"
    elif any(k in desc_key for k in ["煙", "菸", "蒂"]):
        return "🚬 環境汙染 (Cigarette)", "偵測到菸蒂亂丟。此物質含毒性且難以分解，請立即清除以免汙染校園土壤。"
    else:
        return "🗑️ 一般廢棄物 (General)", "系統無法明確辨識特定回收特徵。建議丟入一般垃圾桶，並通知清潔人員巡視。"

# ==========================================
#  頁面導航
# ==========================================
def go_to_report(): st.session_state.page = 'report'
def go_to_home(): st.session_state.page = 'home'

# ==========================================
#  頁面 A: 首頁 (使用者端)
# ==========================================
def show_home():
    st.markdown("""
    <div class="hero-box">
        <h1>TKU ECO PLATFORM</h1>
        <p>淡江大學環境平台 • 永續校園守護者</p>
    </div>
    """, unsafe_allow_html=True)
    
    # 讀取最新數據
    df = st.session_state.df_reports
    
    # 數據儀表板
    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    c1, c2, c3 = st.columns(3)
    with c1: st.metric("空氣品質 AQI", "45 (Good)")
    with c2: st.metric("累積通報數", f"{len(df)}")
    with c3: st.metric("待處理案件", f"{len(df[df['status']=='待處理'])}")
    st.markdown('</div>', unsafe_allow_html=True)

    col_btn, _ = st.columns([1, 2])
    with col_btn:
        st.button("📸 立即通報問題", on_click=go_to_report, use_container_width=True)

    # 地圖與最新動態
    m1, m2 = st.columns([2, 1])
    with m1:
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        st.markdown("### 🗺️ 校園熱點地圖")
        if not df.empty:
            st.map(df, latitude='lat', longitude='lon', size=30, zoom=15)
        st.markdown('</div>', unsafe_allow_html=True)
        
    with m2:
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        st.markdown("### 🔔 最新動態")
        if not df.empty:
            # 顯示最後 3 筆
            for index, row in df.tail(3).iloc[::-1].iterrows():
                st.markdown(f"""
                <div style="border-bottom: 1px solid #eee; padding-bottom: 10px; margin-bottom: 10px;">
                    <span style="color:#1B4D3E; font-weight:bold;">{row['type']}</span> 
                    <span style="color:#999; font-size:0.8rem;">{row['time']}</span><br>
                    {row['desc']}
                </div>
                """, unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)

# ==========================================
#  頁面 B: 填報頁
# ==========================================
def show_report():
    st.markdown('<div class="glass-card" style="padding: 15px; display: flex; align-items: center;">', unsafe_allow_html=True)
    c1, c2 = st.columns([1, 8])
    with c1: st.button("⬅️", on_click=go_to_home)
    with c2: st.markdown("<h3 style='margin:0;'>建立環境通報單</h3>", unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

    col_L, col_R = st.columns(2)
    with col_L:
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        st.markdown("#### 1. 影像證據")
        tab1, tab2 = st.tabs(["📸 拍照", "📂 上傳"])
        img_file = None
        with tab1: 
            cam = st.camera_input("拍攝")
            if cam: img_file = cam
        with tab2: 
            up = st.file_uploader("選擇檔案", type=['jpg','png'])
            if up: img_file = up
            
        st.write("---")
        desc = st.text_area("#### 2. 狀況描述", placeholder="請描述您看到的問題...")
        st.markdown('</div>', unsafe_allow_html=True)

    with col_R:
        st.markdown('<div class="glass-card">', unsafe_allow_html=True)
        st.markdown("#### 3. 地點鎖定")
        loc_name = st.selectbox("📍 選擇校園地標", list(TKU_LOCATIONS.keys()))
        coords = TKU_LOCATIONS[loc_name]
        
        st.write("")
        submit = st.button("🚀 提交報告", type="primary", use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

    if submit:
        if not img_file or not desc:
            st.error("請補全照片與描述！")
        else:
            ai_type, ai_advice = ai_analyze_image(img_file, desc)
            
            # 寫入資料庫
            new_data = {
                "lat": coords['lat'], "lon": coords['lon'], 
                "desc": desc, "type": ai_type, 
                "time": datetime.now().strftime("%Y-%m-%d %H:%M"),
                "status": "待處理"
            }
            # 更新 Session State 和 CSV
            updated_df = save_report(new_data)
            st.session_state.df_reports = updated_df
            
            st.markdown(f"""
            <div class="glass-card" style="border-left: 5px solid #1B4D3E;">
                <h3 style="color:#1B4D3E;">✅ 通報成功！AI 分析報告：</h3>
                <p><b>類別：</b> {ai_type}</p>
                <p><b>建議：</b> {ai_advice}</p>
            </div>
            """, unsafe_allow_html=True)
            time.sleep(3)
            go_to_home()
            st.rerun()

# ==========================================
#  頁面 C: 管理員後台 (Backend)
# ==========================================
def show_admin():
    st.title("🔐 管理員後台")
    password = st.sidebar.text_input("輸入管理員密碼", type="password")
    
    if password == "admin123":  # 預設密碼
        st.success("登入成功")
        
        st.markdown("### 📋 所有通報紀錄")
        df = load_data()
        
        # 顯示互動式表格
        edited_df = st.data_editor(df, num_rows="dynamic")
        
        # 儲存修改
        if st.button("💾 儲存修改"):
            edited_df.to_csv(DB_FILE, index=False)
            st.session_state.df_reports = edited_df
            st.success("資料庫已更新！")
            
        # 下載報表
        csv = df.to_csv(index=False).encode('utf-8-sig')
        st.download_button("📥 下載完整報表 (CSV)", csv, "tku_report.csv", "text/csv")
        
        # 地圖檢視
        st.markdown("### 🗺️ 全校汙染分佈")
        st.map(df, latitude='lat', longitude='lon')
    else:
        if password:
            st.error("密碼錯誤")
        st.info("請輸入密碼以存取後台資料。")

# ==========================================
#  主程式路由
# ==========================================
# 側邊欄導航
st.sidebar.title("功能選單")
menu = st.sidebar.radio("前往", ["首頁 (Home)", "管理後台 (Admin)"])

if menu == "首頁 (Home)":
    if st.session_state.page == 'home':
        show_home()
    elif st.session_state.page == 'report':
        show_report()
elif menu == "管理後台 (Admin)":
    show_admin()