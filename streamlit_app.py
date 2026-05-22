import streamlit as st

# 웹 앱 제목 설정
st.title("🚚 배송비 안내 프로그램")
st.subheader("결제 금액과 회원 자격을 입력하시면 총 금액을 계산해 드립니다.")

st.divider() # 구분선

# 1. 사용자 입력 받기
# 라디오 버튼을 이용해 'y', 'n'을 직관적으로 선택하게 합니다.
member = st.radio(
    "정기 회원 구분을 선택해 주세요.",
    options=["정기 회원 (y)", "일반 회원 (n)"],
    index=1 # 기본값을 일반 회원으로 설정
)

# 숫자를 입력받는 컴포넌트 (기본값 0, 최소값 0, 1000원 단위로 조절 가능)
total = st.number_input("주문 금액은 얼마입니까? (원)", min_value=0, value=0, step=1000)

st.divider() # 구분선

# 2. 배송비 계산 및 결과 출력
if total > 0: # 주문 금액이 입력되었을 때만 계산 시작
    if "정기 회원" in member:
        shipping_fee = 0
        st.info("💡 정기 회원으로 배송비가 면제됩니다.")
    else:
        shipping_fee = 3000
        st.warning("⚠️ 일반 회원은 배송비 3,000원이 부과됩니다.")
    
    # 총 결제 금액 계산
    final_total = total + shipping_fee
    
    # 결과 보여주기 (강조 효과)
    st.success(f"### 💳 최종 총 금액은 **{final_total:,}원** 입니다.")
else:
    st.info("주문 금액을 입력하시면 최종 결제 금액이 표시됩니다.")