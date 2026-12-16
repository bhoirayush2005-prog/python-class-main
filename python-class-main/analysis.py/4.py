import matplotlib.pyplot as plt

subjects = ["Python", "DSA", "ADBMS", "NT"]
sub_avg = [76, 85.33, 86, 76]

plt.plot(
    subjects,
    sub_avg,
    color="red",
    marker="o",
    linestyle="-",
    linewidth=1,
    markersize=8,
)

plt.title("Subject wise average")
plt.xlabel("Subject")
plt.ylabel("Average Marks")
plt.ylim(0, 100)
plt.grid(True)
plt.show()