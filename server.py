# First Fit Memory Allocation

blocks = [150, 400, 250, 500]
processes = [120, 230, 300, 100]

allocation = [-1]*len(processes)
internal_frag = 0
original = blocks.copy()

for i in range(len(processes)):
    for j in range(len(blocks)):
        if blocks[j] >= processes[i]:
            allocation[i] = j
            internal_frag += blocks[j] - processes[i]
            blocks[j] = -1
            break

print("Process Allocation:")
print("Process No.\tProcess Size\tBlock Allocated")

for i in range(len(processes)):
    print(f"P{i+1}\t\t{processes[i]} KB\t\tBlock {allocation[i]+1}")

print("\nFinal Memory Allocation:")

for i in range(len(original)):
    for p in range(len(processes)):
        if allocation[p] == i:
            frag = original[i] - processes[p]
            print(f"Block {i+1} ({original[i]} KB): Allocated to P{p+1} ({processes[p]} KB), Internal Fragmentation: {frag} KB")

print("\nTotal Internal Fragmentation:", internal_frag, "KB")
print("External Fragmentation: 0 KB")

#External fragmentation occurs when free memory blocks exist but cannot be used by processes.

#Here all blocks are allocated, and unused memory is inside blocks, not separate.

#✅ External Fragmentation = 0 KB