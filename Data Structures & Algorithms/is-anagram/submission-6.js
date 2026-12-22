class Solution {
    /**
     * @param {string} s
     * @param {string} t
     * @return {boolean}
     */
    isAnagram(s, t) {
        let sizeS = s.length;
        let sizeT = t.length;

        let arr1 = s.split('');
        let arr2 = t.split('');

        s = arr1.sort().toString();
        t = arr2.sort().toString();

        if( s == t){
            return true;
        }
        else{
            return false;
        }

    }
}