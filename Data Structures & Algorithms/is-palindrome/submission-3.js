class Solution {
    /**
     * @param {string} s
     * @return {boolean}
     */
    isPalindrome(s) {
            s = s.toLowerCase();
    let arr = s.split('');

    arr = arr.filter(str => str >= 'A' && str <= 'z' || (str >= '0' && str <= '9'));
    s = arr.toString();

    arr = arr.reverse();
    let r = arr.toString();

    if( s == r){
        return true;
    }
    else{
        return false;
    }
    }
}
