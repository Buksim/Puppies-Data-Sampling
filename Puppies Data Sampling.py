import numpy as np

# Below is and Array that Represents the Puppies we have in our sample, Where 1
# Represents the Puppies with Blue Eyes, and 0 represents the Puppies with Hazel Eyes

np.random.seed(42)

Puppies = np.array([1,0,1,1,1,1,0,0,0,0,1,1,1,1,1,1,1,1,1,1])

# Fnding the Proportion of Puppies with Blue Eyes in the above Array
# Storing this Value in a Variable P

P=Puppies.mean()
print("Mean", P)
print("Standard Deviation", Puppies.std())
print("Variance", Puppies.var())

# Using Numpy's Random Choice to Simulate 5 Draws from the Puppies Array
np.random.choice(Puppies, size=(1,5), replace=True)
np.random.choice(Puppies, size=(1,5), replace=True).mean()

# Proportion Of Sample with Blue Eyes in 0.8

# Repeating the Above to Obtain 10,000 Additional Proportions, where each Sample was of Size 
# 5. Storing these in a Variable Called Sample_Props
print("\nSampling Distribution with Size 5 \n")
Sample_Props = []
for i in range(10000):
    Sample = np.random.choice(Puppies, 5, replace=True)
    Sample_Props.append(Sample.mean())
Sample_Props = np.array(Sample_Props)

# The Mean of the Samoling Distribution
Sample_Mean = Sample_Props.mean()
print("Mean", Sample_Props.mean())
print("Standard Deviation", Sample_Props.std())
print("Variance", Sample_Props.var())

print("\nSampling Distribution with Size 20 \n")

# Let's Repeat all thee Steps with a New Sample, This Time Size 20.
Twenty_Sample_Props = []
for i in range(10000):
    Sample = np.random.choice(Puppies, 20, replace=True)
    Twenty_Sample_Props.append(Sample.mean())
Twenty_Sample_Props = np.arrat(Twenty_Sample_Props)

print("New Mean", Twenty_Sample_Props.mean())
print("New Standard Deviation", Twenty_Sample_Props.std())
print("New Variance", Twenty_Sample_Props.var())