class Solution {
    fun totalReplacements(ranks: IntArray): Int {
        var current = ranks[0]
        var replacements = 0
        for (i in ranks.indices) {
            val student = ranks[i]
            if (student < current) {
                current = student
                replacements++
            }
        }
        return replacements
    }
}
