# Get subject marks from the user
maths = float(input("Enter Maths mark: "))
physics = float(input("Enter Physics mark: "))
chemistry = float(input("Enter Chemistry mark: "))
biology = float(input("Enter Biology mark: "))

# Calculate Engineering Cutoff
eng_cutoff = (maths / 2) + (physics / 4) + (chemistry / 4)

# Calculate Medical Cutoff
med_cutoff = (biology / 2) + (physics / 4) + (chemistry / 4)

# Display the cutoffs
print("\n--- Cutoff Results ---")
print("Engineering Cutoff: {:.2f}".format(eng_cutoff))
print("Medical Cutoff: {:.2f}".format(med_cutoff))


'''
Enter Maths mark: 95
Enter Physics mark: 90
Enter Chemistry mark: 85
Enter Biology mark: 92

--- Cutoff Results ---
Engineering Cutoff: 90.00
Medical Cutoff: 89.25
'''