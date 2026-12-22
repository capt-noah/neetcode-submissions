class Solution {
    /**
     * @param {number[]} nums
     * @param {number} target
     * @return {number[]}
     */
    twoSum(nums, target) {
        const numsMap = new Map();
        let size = nums.length;
        let arr = [];

        for( let i = 0; i < size; i++){
            let n = numsMap.get(target - nums[i]);

            if( n == null){
                numsMap.set(nums[i], i);
            }
            else{
                arr = [n, i];
                return arr;
            }
        }

        return arr;
        
    }
}
