import pandas as pd
import streamlit as st

st.set_page_config(page_title='体づくりダッシュボード', page_icon='💪')
st.title('💪 体づくりダッシュボード')

# 読む
df = pd.read_csv('taiju.csv', parse_dates=['date'], index_col='date')

# 列を足す（前処理）
df['脂肪の重さ'] = df['weight_kg'] * df['body_fat_pct'] / 100
df['7日平均'] = df['weight_kg'].rolling(7).mean()

# 最初の7日と最後の7日をくらべる
hajime = df.head(7).mean()
saigo = df.tail(7).mean()
sa = saigo - hajime

sa = saigo - hajime

kaishi = df.index[0]
saishin = df.index[-1]

st.write(f'計測期間：{kaishi:%Y年%m月%d日} 〜 {saishin:%Y年%m月%d日}（{len(df)}日間）')
st.write('毎朝の体重計のデータを、Pythonで集計しています。')

st.subheader('最近7日間の平均')
st.caption('下の小さい数字は、計測を始めた最初の7日間の平均との差です。')
st.metric('体重 kg', round(saigo['weight_kg'], 1), round(sa['weight_kg'], 1))
st.metric('体重 kg', round(saigo['weight_kg'], 1), round(sa['weight_kg'], 1))
st.metric('脂肪の重さ kg', round(saigo['脂肪の重さ'], 1), round(sa['脂肪の重さ'], 1))
st.metric('筋肉量 kg', round(saigo['muscle_mass_kg'], 1), round(sa['muscle_mass_kg'], 1))

# グラフ
st.subheader('体重')
st.line_chart(df[['weight_kg', '7日平均']])

st.subheader('脂肪の重さ')
st.line_chart(df['脂肪の重さ'])

st.subheader('筋肉量')
st.line_chart(df['muscle_mass_kg'])
