from tools.scheme_data import SCHEMES


def find_schemes(user_profile: dict):
    eligible = []

    income = user_profile.get("income", 0)

    for scheme in SCHEMES:

        # If scheme has no income limit → include
        if scheme["income_limit"] is None:
            eligible.append(scheme)
            continue

        # Check income eligibility
        if income <= scheme["income_limit"]:
            eligible.append(scheme)

    return eligible