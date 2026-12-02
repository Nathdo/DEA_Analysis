EFFICIENCY_YEARS = range(2014, 2024)
EFFECTIVENESS_WINDOWS = [(2014, 2021), (2016, 2023)]
EFFECTIVENESS_VARIABLES = ["Students", "Publications"]
GROWTH_VARIABLES = ["Students", "Publications"]

TOLERANCE = 1e-6

GROUPS = {
    "University": ([1], "crs"),
    "College": ([2], "crs"),
    "Combined": ([1, 2], "vrs"),
}

EXPERIMENTS = {
    "Infrastructure Productivity": (
        ["Administrative_Staff", "Gross_Area"],
        ["Publications"],
    ),
    "Operational Efficiency": (
        ["Salary_Expenses", "Administrative_Staff"],
        ["Income", "Students"],
    ),
    "Research Output Efficiency": (
        ["Teaching_Research_Expenses", "Senior_Staff"],
        ["Citations"],
    ),
    "Student Recruitment Efficiency": (
        ["Marketing_Expenses", "Administrative_Staff"],
        ["First_Year_Students"],
    ),
}
