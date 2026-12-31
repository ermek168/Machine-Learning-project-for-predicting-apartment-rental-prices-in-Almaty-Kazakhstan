"""Launch with python -m streamlit run app.py."""
import streamlit as st
from rent_model import estimate, load_data, train_model

st.set_page_config(page_title="Almaty Rent", layout="centered")


@st.cache_resource
def prepare():
    df = load_data()
    return df, train_model(df)


data, model = prepare()
st.title("Almaty rent estimator")
st.caption("Monthly asking prices in tenge · 254 listings · 19 November 2026")
district = st.selectbox("District", sorted(data.district.unique()), index=2)
sample = data[data.district == district]
with st.form("apartment"):
    a, b = st.columns(2)
    area = a.number_input("Floor area (m²)", 20.0, 154.8, 55.0, 0.5)
    rooms = b.selectbox("Rooms", [1, 2, 3, 4], index=1)
    floor = a.number_input("Apartment floor", 1, 23, 4)
    floors = b.number_input("Floors in building", 5, 33, 12)
    condition = a.selectbox("Condition", ["new_or_recent", "maintained", "renovated", "older_clean"],
                            format_func=lambda x: x.replace("_", " ").capitalize())
    furniture = b.selectbox("Furnishing", ["full", "partial"], format_func=str.capitalize)
    distance = st.number_input("Straight-line distance to IITU / MUIT (km)", 0.97, 13.17,
                               float(sample.Distance_to_MUIT_km.median()), 0.01, key=f"km_{district}")
    st.caption("The default distance is the district sample median. Adjust it for the apartment.")
    submitted = st.form_submit_button("Estimate monthly rent", type="primary")
if submitted:
    row = dict(district=district, area_m2=area, rooms=rooms, floor=floor,
               total_floors=floors, condition=condition, furnishing=furniture,
               Distance_to_MUIT_km=distance)
    try:
        price = estimate(model, data, row)
    except ValueError as exc:
        st.error(str(exc))
    else:
        left, right = st.columns(2)
        left.metric("Estimated monthly rent", f"{price:,} ₸")
        right.metric("District median", f"{sample.monthly_rent_kzt.median():,.0f} ₸")
        st.caption(f"{district} · {rooms} room(s) · {area:g} m² · floor {floor}/{floors} · "
                   f"{condition.replace('_', ' ')} · {furniture} furnishing · {distance:.2f} km")
        if not sample.Distance_to_MUIT_km.min() <= distance <= sample.Distance_to_MUIT_km.max():
            st.warning("Distance falls outside this district’s sample range.")
st.subheader(f"{district} · {len(sample)} listings")
st.scatter_chart(sample, x="area_m2", y="monthly_rent_kzt", color="#087F72")
st.caption("Area in m² and advertised rent in KZT. The sample covers five districts.")
with st.expander("How reliable is this estimate?"):
    st.write("The random forest uses eight features. Its average absolute error was 83,088 ₸ "
             "on 39 held-out listings and 119,540 ₸ when testing on unseen complexes across five folds. "
             "Individual errors can be much larger. These historical asking prices do not track current leases.")
