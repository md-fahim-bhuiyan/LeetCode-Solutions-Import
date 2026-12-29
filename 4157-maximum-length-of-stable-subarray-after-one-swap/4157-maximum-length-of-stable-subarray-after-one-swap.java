class Solution {
    private int[] nums;
    private int[] badEdges;
    private Map<Integer, int[]> indicesByValue;
    private Map<Long, int[]> swappableIndices;

    public int maxLengthSubarray(int[] nums) {
        this.nums = nums;
        int length = nums.length;
        if (length == 1) {
            return 1;
        }

        int badTotal = 0;
        for (int i = 0; i < length - 1; i++) {
            if (Math.abs((long) nums[i] - nums[i + 1]) > 1) {
                badTotal++;
            }
        }
        if (badTotal == 0) {
            return length;
        }
        badEdges = new int[badTotal];
        int badPosition = 0;
        for (int i = 0; i < length - 1; i++) {
            if (Math.abs((long) nums[i] - nums[i + 1]) > 1) {
                badEdges[badPosition++] = i;
            }
        }

        buildIndexes();

        int longest = 1;
        int left = 0;
        int firstBad = 0;
        int endBad = 0;
        for (int right = 0; right < length; right++) {
            while (endBad < badTotal && badEdges[endBad] < right) {
                endBad++;
            }
            while (!canFixWindow(left, right, firstBad, endBad)) {
                left++;
                while (firstBad < badTotal && badEdges[firstBad] < left) {
                    firstBad++;
                }
            }
            longest = Math.max(longest, right - left + 1);
        }
        return longest;
    }

    private void buildIndexes() {
        int length = nums.length;

        Map<Integer, List<Integer>> valueBuckets = new HashMap<>();
        for (int index = 0; index < length; index++) {
            valueBuckets.computeIfAbsent(nums[index], k -> new ArrayList<>()).add(index);
        }
        indicesByValue = new HashMap<>();
        for (Map.Entry<Integer, List<Integer>> entry : valueBuckets.entrySet()) {
            indicesByValue.put(entry.getKey(), toArray(entry.getValue()));
        }

        Map<Long, List<Integer>> swappableBuckets = new HashMap<>();
        for (int index = 1; index < length - 1; index++) {
            int value = nums[index];
            int previousValue = nums[index - 1];
            int nextValue = nums[index + 1];
            int minReplacement = Math.max(previousValue, nextValue) - 1;
            int maxReplacement = Math.min(previousValue, nextValue) + 1;
            for (int replacement = minReplacement; replacement <= maxReplacement; replacement++) {
                long offset = (long) replacement - value;
                if (offset > -3 && offset < 3) {
                    long key = (long) value * 5 + offset + 2;
                    swappableBuckets.computeIfAbsent(key, k -> new ArrayList<>()).add(index);
                }
            }
        }
        swappableIndices = new HashMap<>();
        for (Map.Entry<Long, List<Integer>> entry : swappableBuckets.entrySet()) {
            swappableIndices.put(entry.getKey(), toArray(entry.getValue()));
        }
    }

    private static int[] toArray(List<Integer> list) {
        int[] result = new int[list.size()];
        for (int i = 0; i < result.length; i++) {
            result[i] = list.get(i);
        }
        return result;
    }

    private static int lowerBound(int[] sortedIndices, int target) {
        int low = 0;
        int high = sortedIndices.length;
        while (low < high) {
            int middle = (low + high) >>> 1;
            if (sortedIndices[middle] < target) {
                low = middle + 1;
            } else {
                high = middle;
            }
        }
        return low;
    }

    private static int upperBound(int[] sortedIndices, int target) {
        int low = 0;
        int high = sortedIndices.length;
        while (low < high) {
            int middle = (low + high) >>> 1;
            if (sortedIndices[middle] <= target) {
                low = middle + 1;
            } else {
                high = middle;
            }
        }
        return low;
    }

    private static boolean containsIndex(int[] sortedIndices, int low, int high) {
        if (low > high) {
            return false;
        }
        int position = lowerBound(sortedIndices, low);
        return position < sortedIndices.length && sortedIndices[position] <= high;
    }

    private int valueAfterSwap(int index, int first, int second) {
        if (index == first) {
            return nums[second];
        }
        if (index == second) {
            return nums[first];
        }
        return nums[index];
    }

    private boolean isValidSwap(int first, int second, int left, int right, int firstBad, int endBad) {
        for (int i = firstBad; i < endBad; i++) {
            int edge = badEdges[i];
            if (edge != first - 1 && edge != first && edge != second - 1 && edge != second) {
                return false;
            }
        }
        int[] affectedEdges = {first - 1, first, second - 1, second};
        for (int edge : affectedEdges) {
            if (edge >= left && edge < right) {
                long valueLeft = valueAfterSwap(edge, first, second);
                long valueRight = valueAfterSwap(edge + 1, first, second);
                if (Math.abs(valueLeft - valueRight) > 1) {
                    return false;
                }
            }
        }
        return true;
    }

    private boolean tryPartner(int target, int partner, int left, int right, int firstBad, int endBad) {
        if (partner < left || partner > right || partner == target) {
            return false;
        }
        return isValidSwap(target, partner, left, right, firstBad, endBad);
    }

    private boolean canFixWindow(int left, int right, int firstBad, int endBad) {
        int badCount = endBad - firstBad;
        if (badCount == 0) {
            return true;
        }
        if (badCount > 4) {
            return false;
        }

        int earliestBad = badEdges[firstBad];

        for (int shift = 0; shift < 2; shift++) {
            int target = earliestBad + shift;

            int uncoveredEdge = -1;
            for (int i = firstBad; i < endBad; i++) {
                int edge = badEdges[i];
                if (edge != target - 1 && edge != target) {
                    uncoveredEdge = edge;
                    break;
                }
            }

            if (uncoveredEdge < 0) {
                int minValue = Integer.MIN_VALUE;
                int maxValue = Integer.MAX_VALUE;
                if (target > left) {
                    int neighborValue = nums[target - 1];
                    minValue = neighborValue - 1;
                    maxValue = neighborValue + 1;
                }
                if (target < right) {
                    int neighborValue = nums[target + 1];
                    if (neighborValue - 1 > minValue) {
                        minValue = neighborValue - 1;
                    }
                    if (neighborValue + 1 < maxValue) {
                        maxValue = neighborValue + 1;
                    }
                }
                long targetValue = nums[target];
                for (int donorValue = minValue; donorValue <= maxValue; donorValue++) {
                    int[] donorIndices = indicesByValue.get(donorValue);
                    if (donorIndices == null) {
                        continue;
                    }
                    int insideCount = upperBound(donorIndices, right) - lowerBound(donorIndices, left);
                    if (donorIndices.length > insideCount) {
                        return true;
                    }
                    long offset = targetValue - donorValue;
                    if (offset > -3 && offset < 3) {
                        int[] innerIndices = swappableIndices.get((long) donorValue * 5 + offset + 2);
                        if (innerIndices != null
                                && (containsIndex(innerIndices, left + 1, target - 2)
                                || containsIndex(innerIndices, target + 2, right - 1))) {
                            return true;
                        }
                    }
                }
            }

            if (tryPartner(target, left, left, right, firstBad, endBad)
                    || tryPartner(target, right, left, right, firstBad, endBad)
                    || tryPartner(target, target - 1, left, right, firstBad, endBad)
                    || tryPartner(target, target + 1, left, right, firstBad, endBad)) {
                return true;
            }
            if (uncoveredEdge >= 0
                    && (tryPartner(target, uncoveredEdge, left, right, firstBad, endBad)
                    || tryPartner(target, uncoveredEdge + 1, left, right, firstBad, endBad))) {
                return true;
            }
        }
        return false;
    }
}