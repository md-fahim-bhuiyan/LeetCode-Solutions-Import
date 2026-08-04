#include <stdlib.h>
#include <limits.h>

int* findMissingElements(int* nums, int numsSize, int* returnSize) {
    // Find smallest and largest elements
    int smallest = INT_MAX;
    int largest = INT_MIN;

    for (int i = 0; i < numsSize; i++) {
        if (nums[i] < smallest)
            smallest = nums[i];
        if (nums[i] > largest)
            largest = nums[i];
    }

    int range = largest - smallest + 1;

    // Hash array to mark existing numbers
    int *present = (int *)calloc(range, sizeof(int));

    for (int i = 0; i < numsSize; i++) {
        present[nums[i] - smallest] = 1;
    }

    // Count missing numbers
    int count = 0;
    for (int i = 0; i < range; i++) {
        if (!present[i])
            count++;
    }

    // Store missing numbers
    int *ans = (int *)malloc(count * sizeof(int));
    int index = 0;

    for (int i = 0; i < range; i++) {
        if (!present[i]) {
            ans[index++] = smallest + i;
        }
    }

    free(present);

    *returnSize = count;
    return ans;
}