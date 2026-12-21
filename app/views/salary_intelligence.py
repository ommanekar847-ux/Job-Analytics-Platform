"""
Salary Intelligence — salary distributions, comparisons, and analysis.
"""

import streamlit as st
from app.components.metrics_card import page_header, section_header, empty_state
from app.components.chart_helpers import horizontal_bar, histogram, box_plot
from app.components.filters import render_sidebar_filters
from analytics import salary_analytics
from app.theme import COLORS
from config.settings import EXCHANGE_RATES

def render():
    page_header("Salary Intelligence", "Compensation trends across skills, locations, and experience levels")

    filters = render_sidebar_filters()
    country = filters["country"]
    source = filters["source_dataset"]
    rate = EXCHANGE_RATES["INR"]
    try:
        tab1, tab2, tab3, tab4 = st.tabs([
            "Distribution", "By Skill", "By Location", "By Experience"
        ])

        with tab1:
            section_header("Salary Distribution (INR)")     
            sal_df = salary_analytics.get_salary_distribution(country=country, source_dataset=source)
            sal_df["avg_salary_usd"] = sal_df["avg_salary_usd"] * rate
            if not sal_df.empty:
                col1, col2, col3 = st.columns(3)
                with col1:
                    st.metric("Median", f"₹{sal_df['avg_salary_usd'].median():,.0f}")
                with col2:
                    st.metric("Mean", f"₹{sal_df['avg_salary_usd'].mean():,.0f}")
                with col3:
                   st.metric("Std Dev", f"₹{sal_df['avg_salary_usd'].std():,.0f}")

                fig = histogram(sal_df, x="avg_salary_usd", nbins=50, color=COLORS["secondary"])
                st.plotly_chart(fig, use_container_width=True)
            else:
                empty_state("No salary data available")

        with tab2:
            section_header("Top Paying Skills", "Skills with the highest average salaries (min 5 postings)")
            skill_sal_df = salary_analytics.get_top_paying_skills(
                limit=15, country=country, source_dataset=source
            )
            skill_sal_df["avg_salary"] = skill_sal_df["avg_salary"] * rate
            if not skill_sal_df.empty:
                fig = horizontal_bar(skill_sal_df, x="avg_salary", y="skill_name", color=COLORS["secondary"])
                fig.update_layout(xaxis_title="Salary (INR)")
                st.plotly_chart(fig, use_container_width=True)
                with st.expander("View details"):
                    st.dataframe(skill_sal_df, use_container_width=True, hide_index=True)
            else:
                empty_state("Not enough data for salary-by-skill analysis")

        with tab3:
            section_header("Average Salary by City")
            city_sal_df = salary_analytics.get_salary_by_city(
                limit=15, country=country, source_dataset=source
            )
            city_sal_df["avg_salary"] = city_sal_df["avg_salary"] * rate
            if not city_sal_df.empty:
                fig = horizontal_bar(city_sal_df, x="avg_salary", y="city", color=COLORS["accent"])
                fig.update_layout(xaxis_title="Salary (INR)")
                st.plotly_chart(fig, use_container_width=True)
            else:
                empty_state("Not enough data for salary-by-city analysis")

        with tab4:
            section_header("Salary Distribution by Experience Level")
            exp_sal_df = salary_analytics.get_salary_by_experience(country=country, source_dataset=source)
            exp_sal_df["avg_salary_usd"] = exp_sal_df["avg_salary_usd"] * rate
            if not exp_sal_df.empty:
                fig = box_plot(exp_sal_df, x="level_name", y="avg_salary_usd")
                fig.update_layout(
                 xaxis_title="Experience Level",
                 yaxis_title="Salary (INR)"
                )
                fig.update_layout(xaxis_title="Experience Level", yaxis_title="Salary (INR)")
                st.plotly_chart(fig, use_container_width=True)

                st.markdown("---")
                section_header("Salary by Work Mode")
                wm_sal_df = salary_analytics.get_salary_by_work_mode(country=country, source_dataset=source)
                wm_sal_df["avg_salary"] = wm_sal_df["avg_salary"] * rate
                if not wm_sal_df.empty:
                    fig2 = horizontal_bar(wm_sal_df, x="avg_salary", y="work_mode", color=COLORS["warning"])
                    fig.update_layout(xaxis_title="Salary (INR)")
                    st.plotly_chart(fig2, use_container_width=True)
            else:
                empty_state("Not enough data for salary-by-experience analysis")

    except Exception as e:
        st.error(f"Error loading salary intelligence: {e}")
