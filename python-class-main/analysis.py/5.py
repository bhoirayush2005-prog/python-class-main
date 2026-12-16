plt.bar(
    students,
    std_avg,
    color = ["blue","green","orange","purple","red"]
    
)

plt.title('Subject wise average')
plt.xlabel('subject')
plt.ylabel("Average marks")
plt.ylim(0,100)
plt.grid(False)
plt.show()