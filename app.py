import streamlit as st
import pandas as pd
import joblib

st.set_page_config(page_title="Delhi Weather Forecast", page_icon="🌤️")

st.title("🌤️ Delhi Weather Forecasting")
st.write("Predict tomorrow's average temperature using Machine Learning.")

try:
    model = joblib.load("Delhi_Weather_Model.pkl")
    df = pd.read_csv("Delhi_Weather_Cleaned.csv")

    df["date"] = pd.to_datetime(df["date"])
    df = df.sort_values("date")

    temp = df["temperature_2m_mean"].dropna()

    if len(temp) < 7:
        st.error("Not enough weather data to make a prediction.")
    else:
        today_temp = temp.iloc[-1]
        temp_7_days_before = temp.iloc[-7]
        rolling_avg = temp.tail(7).mean()

        latest_date = df["date"].max()

        st.subheader("Latest Available Weather Data")
        st.write("Date:", latest_date.strftime("%d %B %Y"))
        st.metric("Latest temperature", f"{today_temp:.2f} °C")
        st.metric("Temperature 7 days before forecast date",
                  f"{temp_7_days_before:.2f} °C")
        st.metric("7-day average temperature", f"{rolling_avg:.2f} °C")

        if st.button("Predict Tomorrow's Temperature"):
            input_data = pd.DataFrame(
                [[today_temp, temp_7_days_before, rolling_avg]],
                columns=["lag_1", "lag_7", "rolling_mean_7"]
            )

            prediction = model.predict(input_data)[0]

            st.success(
                f"Predicted temperature: {prediction:.2f} °C"
            )

            st.caption(
                "This prediction is based on the latest date in your dataset."
            )

except Exception as e:
    st.error(f"Something went wrong: {e}")

    st.success(
        f"Predicted Next-Day Temperature: {prediction[0]:.2f} °C"
    )
    st.info("City: Delhi")
