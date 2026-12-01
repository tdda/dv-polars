import polars as pl
from tdda.constraints.api import discover, verify, detect

def heading(line):
    print(f'\n\n{line}\n{"=" * len(line)}\n')

user_data = pl.DataFrame({
    "user_id": [1, 2, 3, 4, 5],
    "age": [25, 30, 22, 45, 95],  # <- includes a very high age
    "email": [
        "user1@example.com", "user2@example.com",
        "invalid-email",  # <- has an invalid email
        "user4@example.com", "user5@example.com"
    ],
    "score": [85.5, 92.0, 78.3, 88.7, 95.2]
})

heading('THE INPUT DATA:')
print(user_data)

constraints = discover(user_data, 'constraints.tdda', inc_rex=True)
heading('AUTO-DISCOVERED CONSTRAINTS:')
print(constraints)

constraints['age'].constraints['max'].value = 80
constraints['email'].constraints['rex'].value = [r"^[^@]+@[^@]+\.[^@]+$"]

verification = verify(user_data, constraints, dense=True)

heading('VERIFICATION WITH HAND-TIGHTENED:')
print(verification)

heading('VERIFICATION AS DATAFRAME:')
pl.Config.set_tbl_cols(-1)
print(verification.to_dataframe())

heading('VERIFICATION OF INDIVIDUAL FAILURES AS DATAFRAME:')

detection = detect(user_data, constraints, per_constraint=True,
                   interleave=True, dense=True)

print(detection, end='\n\n')
bads = detection.detected()

heading('FAILING RECORDS AS DATAFRAME:')
print(bads)

