plt.plot(
    subjects,
    sub_avg,
    color="red",
    marker="o",
    linestyle= "-"
    linewidth= 1,
    markersize = 8

)

plt.title('Subject wise average')
plt.xlable('subject')
plt.ylable("Avrage marks")
plt.ylim(0,100)
plt.xlabel('Subject')
plt.ylabel('Average Marks')
plt.ylim(0,100)
plt.grid(True)
plt.show()