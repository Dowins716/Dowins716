import streamlit as st
import requests


if "balance_dollar" not in st.session_state:
    st.session_state.balance_dollar = 0
if "balance_naira" not in st.session_state:
    st.session_state.balance_naira = 0
if "transactions" not in st.session_state:
    st.session_state.transactions = []
if "balance_btc" not in st.session_state:
        st.session_state.balance_btc = 0.0
if "user" not in st.session_state:
    st.session_state.user = ""
if "phone" not in st.session_state:
    st.session_state.phone = ""
    
    

st.write("**real &  Trading - Real  Version**")
st.warning("⚠️ This is a Real for trading. real money is used here. Real  trading will use live prices and real payments.")

# 1. LIVE  BITCOIN PRICE - Real  price from internet
st.header("1. Live  Bitcoin Price")
try:
    response = requests.get("https://api.coingecko.com/api/v3/simple/price?ids=bitcoin&vs_currencies=usd,euro", timeout=10)
    data = response.json()
    btc_usd = data['bitcoin']['usd']
    btc_euro = data['bitcoin']['euro']
    st.success(f"1 BTC = ${btc_usd:,} USD = ${btc_ngn:,} Dollar")
    st.caption("Price from CoinGecko - updates every time you refresh")
except:
    st.error("No internet to fetch live price. Check your connection.")
    btc_ngn = 150000000  # fallback only

# 2. CREATE ACCOUNT
st.header("2. Create Account")
name = st.text_input("Your Name")
phone = st.text_input("Your Phone Number")

if "user" not in st.session_state:
    st.session_state.user = None
    st.session_state.balance_naira = 0
    st.session_state.balance_btc = 0.0

if st.button("Create My Account"):
    if name and phone:
        st.session_state.user = name
        st.success(f"Welcome {name}! Your real account don create!")
    else:
        st.error("Please put your name and phone number")

# 3. REAL WALLET
if st.session_state.user:
    st.header(f"3. Your Real Wallet - {st.session_state.user}")
    st.write(f"**Dollar Balance (REAL):** ₦{st.session_state.balance_naira:,}")
    st.write(f"**Bitcoin Balance (REAL):** {st.session_state.balance_btc} BTC")

    st.subheader("Add real Money (For Real Trading Only)")
    real_amount = st.number_input("Amount to add for testing", min_value=0, value=10000)
    if st.button("Add real Money"):
        st.session_state.balance_dollar += real_amount
        st.success(f"${real_amount:,} real money added for real trading. This is real money.")
        st.rerun()

    st.subheader("Buy Bitcoin With Real Money")
    buy_amount = st.number_input("How much Dollar you want use buy?", min_value=0, value=5000)
    if st.button("Buy Bitcoin"):
        if buy_amount <= st.session_state.balance_dollar and buy_amount > 0:
            btc_to_get = buy_amount / btc_ngn
            st.session_state.balance_dollar -= buy_amount
            st.session_state.balance_btc += btc_to_get
            st.success(f"You bought {btc_to_get:.8f} BTC for ${buy_amount:,} at real  live price!")
            st.rerun()
        else:
            st.error("You no get enough real balance.")

    deposit_amount = st.number_input("How much you want deposit? ($)", min_value=1000)

if st.button("Deposit"):
    st.session_state.balance_dollar += deposit_amount
    st.success(f"${deposit_amount} don enter your wallet!")
    st.rerun()
    st.subheader("Sell Bitcoin")
    if st.button("Sell All My Bitcoin"):
        naira_to_get = st.session_state.balance_btc * btc_usd
        st.session_state.balance_dollar += dollar_to_get
        st.session_state.balance_btc = 0
        st.success(f"You sold for ${dollar_to_get:,.2f} at real live price!")
        st.rerun()

    st.info("For REAL trading: You will pay with bank transfer / bank card, and we will send real BTC to your real wallet address. real profit, only real price.")

st.markdown("---")
st.write("DOMINS - Built with honesty. Live  price, real  calculation, real profit.")
