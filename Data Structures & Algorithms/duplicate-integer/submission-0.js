class Solution {
    /**
     * @param {number[]} nums
     * @return {boolean}
     */
    hasDuplicate(nums) {
        let numsMap = new Map();
        let size = nums.length;

        for( let i = 0 ; i < size; i++){
            let n = numsMap.get(nums[i]);

            if( n != null){
                return true;
            }
            else{
                numsMap.set(nums[i], i);
            }
        }
        return false;

    }
}
