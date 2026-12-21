
"""
Salary Intelligence — salary distributions, comparisons, and analysis.
Includes ML-based salary prediction.
"""

import streamlit as st

from app.components.metrics_card import (
    page_header,
    section_header,
    empty_state,
)
from app.components.chart_helpers import (
    horizontal_bar,
    histogram,
    box_plot,
)
from app.components.filters import render_sidebar_filters
from analytics import salary_analytics
from app.theme import COLORS

from database import queries
from ml.salary_predictor import predict_salary, get_model_metrics


def render():
    page_header(
        "Salary Intelligence",
        "Compensation trends across skills, locations, and experience levels"
    )

    filters = render_sidebar_filters()
    country = filters["country"]
    source = filters["source_dataset"]

    try:
        tab1, tab2, tab3, tab4, tab5 = st.tabs([
            "Distribution",
            "By Skill",
            "By Location",
            "By Experience",
            "Salary Prediction",
        ])

        # ---------------------------------------------------------
        # TAB 1: SALARY DISTRIBUTION
        # ---------------------------------------------------------
        with tab1:
            section_header("Salary Distribution (USD)")

            sal_df = salary_analytics.get_salary_distribution(
                country=country,
                source_dataset=source
            )

            if not sal_df.empty:
                col1, col2, col3 = st.columns(3)

                with col1:
                    st.metric(
                        "Median",
                        f"${sal_df['avg_salary_usd'].median():,.0f}"
                    )

                with col2:
                    st.metric(
                        "Mean",
                        f"${sal_df['avg_salary_usd'].mean():,.0f}"
                    )

                with col3:
                    st.metric(
                        "Std Dev",
                        f"${sal_df['avg_salary_usd'].std():,.0f}"
                    )

                fig = histogram(
                    sal_df,
                    x="avg_salary_usd",
                    nbins=50,
                    color=COLORS["secondary"]
                )
                st.plotly_chart(fig, use_container_width=True)

            else:
                empty_state("No salary data available")

        # ---------------------------------------------------------
        # TAB 2: SALARY BY SKILL
        # ---------------------------------------------------------
        with tab2:
            section_header(
                "Top Paying Skills",
                "Skills with the highest average salaries (min 5 postings)"
            )

            skill_sal_df = salary_analytics.get_top_paying_skills(
                limit=15,
                country=country,
                source_dataset=source
            )

            if not skill_sal_df.empty:
                fig = horizontal_bar(
                    skill_sal_df,
                    x="avg_salary",
                    y="skill_name",
                    color=COLORS["secondary"]
                )
                st.plotly_chart(fig, use_container_width=True)

                with st.expander("View details"):
                    st.dataframe(
                        skill_sal_df,
                        use_container_width=True,
                        hide_index=True
                    )
            else:
                empty_state(
                    "Not enough data for salary-by-skill analysis"
                )

        # ---------------------------------------------------------
        # TAB 3: SALARY BY LOCATION
        # ---------------------------------------------------------
        with tab3:
            section_header("Average Salary by City")

            city_sal_df = salary_analytics.get_salary_by_city(
                limit=15,
                country=country,
                source_dataset=source
            )

            if not city_sal_df.empty:
                fig = horizontal_bar(
                    city_sal_df,
                    x="avg_salary",
                    y="city",
                    color=COLORS["accent"]
                )
                st.plotly_chart(fig, use_container_width=True)
            else:
                empty_state(
                    "Not enough data for salary-by-city analysis"
                )

        # ---------------------------------------------------------
        # TAB 4: SALARY BY EXPERIENCE
        # ---------------------------------------------------------
        with tab4:
            section_header("Salary Distribution by Experience Level")

            exp_sal_df = salary_analytics.get_salary_by_experience(
                country=country,
                source_dataset=source
            )

            if not exp_sal_df.empty:
                fig = box_plot(
                    exp_sal_df,
                    x="level_name",
                    y="avg_salary_usd"
                )
                fig.update_layout(
                    xaxis_title="Experience Level",
                    yaxis_title="Salary (USD)"
                )
                st.plotly_chart(fig, use_container_width=True)

                st.markdown("---")
                section_header("Salary by Work Mode")

                wm_sal_df = salary_analytics.get_salary_by_work_mode(
                    country=country,
                    source_dataset=source
                )

                if not wm_sal_df.empty:
                    fig2 = horizontal_bar(
                        wm_sal_df,
                        x="avg_salary",
                        y="work_mode",
                        color=COLORS["warning"]
                    )
                    st.plotly_chart(
                        fig2,
                        use_container_width=True
                    )
            else:
                empty_state(
                    "Not enough data for salary-by-experience analysis"
                )

        # ---------------------------------------------------------
        # TAB 5: ML SALARY PREDICTION
        # ---------------------------------------------------------
        with tab5:
            section_header(
                "AI Salary Prediction",
                "Estimate salary using skills, experience, and work location"
            )

            st.info(
                "This prediction uses the trained Random Forest "
                "Machine Learning model."
            )

            # Load skills from database
            try:
                skills_df = queries.get_all_skills_list()

                if (
                    skills_df is None
                    or skills_df.empty
                    or "skill_name" not in skills_df.columns
                ):
                    st.warning(
                        "No skills found in the database. "
                        "Please check your database."
                    )
                    skill_options = []
                else:
                    skill_options = sorted(
                        skills_df["skill_name"]
                        .dropna()
                        .astype(str)
                        .unique()
                        .tolist(),
                        key=str.lower
                    )

            except Exception as e:
                st.error(f"Could not load skills: {e}")
                skill_options = []

            st.markdown("### Enter your details")

            col1, col2 = st.columns(2)

            with col1:
                selected_skills = st.multiselect(
                    "Select your technical skills",
                    options=skill_options,
                    placeholder="Choose Python, SQL, React, etc."
                )

                experience = st.selectbox(
                    "Experience Level",
                    ["Entry", "Mid", "Senior", "Lead"]
                )

            with col2:
                work_mode = st.selectbox(
                    "Preferred Work Mode",
                    ["onsite", "hybrid", "remote"],
                    format_func=lambda x: x.capitalize()
                )

                country_choice = st.selectbox(
                    "Country",
                    ["India", "Other country"]
                )

                location_type = st.selectbox(
                    "Location Type",
                    ["Metro city", "Non-metro city"]
                )

            st.caption(
                "Note: The model uses a metro/non-metro indicator, "
                "not the exact city name."
            )

            st.markdown("---")

            if st.button(
                "Predict Salary",
                type="primary",
                use_container_width=True
            ):
                if not selected_skills:
                    st.warning(
                        "Please select at least one technical skill."
                    )
                else:
                    try:
                        is_india = country_choice == "India"
                        is_metro = location_type == "Metro city"

                        result = predict_salary(
                            skills=selected_skills,
                            experience_level=experience,
                            work_mode=work_mode,
                            is_metro=is_metro,
                            is_india=is_india,
                        )

                        st.success("Salary prediction completed!")

                        st.markdown("### Estimated Salary")

                        st.metric(
                            "Predicted Annual Salary",
                            f"${result['predicted_salary']:,.0f} USD"
                        )

                        range_col1, range_col2 = st.columns(2)

                        with range_col1:
                            st.metric(
                                "Lower Estimate",
                                f"${result['salary_low']:,.0f}"
                            )

                        with range_col2:
                            st.metric(
                                "Upper Estimate",
                                f"${result['salary_high']:,.0f}"
                            )

                        st.caption(
                            "The lower and upper estimates represent "
                            "the 10th and 90th percentiles of predictions "
                            "from individual Random Forest trees. "
                            "They are not guaranteed salary limits."
                        )

                        with st.expander("View prediction details"):
                            st.write("**Selected Experience:**", experience)
                            st.write(
                                "**Selected Skills:**",
                                ", ".join(selected_skills)
                            )
                            st.write(
                                "**Work Mode:**",
                                work_mode.capitalize()
                            )
                            st.write("**Country:**", country_choice)
                            st.write("**Location Type:**", location_type)

                    except FileNotFoundError:
                        st.error(
                            "Salary prediction model was not found. "
                            "Please train it using: "
                            "python scripts/train_model.py"
                        )

                    except Exception as e:
                        st.error(f"Prediction failed: {e}")

            # Show saved model evaluation information
            with st.expander("View Model Performance"):
                try:
                    metrics = get_model_metrics()

                    if metrics:
                        metric_col1, metric_col2, metric_col3 = (
                            st.columns(3)
                        )

                        with metric_col1:
                            st.metric(
                                "Test R²",
                                f"{metrics.get('r2', 0):.4f}"
                            )

                        with metric_col2:
                            st.metric(
                                "Test MAE",
                                f"${metrics.get('mae', 0):,.0f}"
                            )

                        with metric_col3:
                            st.metric(
                                "Test RMSE",
                                f"${metrics.get('rmse', 0):,.0f}"
                            )

                        st.caption(
                            "These are evaluation metrics from the "
                            "held-out test dataset. R² is not prediction "
                            "accuracy as a percentage."
                        )
                    else:
                        st.warning(
                            "Model evaluation metrics are not available."
                        )

                except Exception as e:
                    st.warning(
                        f"Could not load model metrics: {e}"
                    )

    except Exception as e:
        st.error(f"Error loading salary intelligence: {e}")
