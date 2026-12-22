class Solution {
    /**
     * @param {string} s
     * @param {string} t
     * @return {boolean}
     */
    isAnagram(s, t) {
    let sizeS = s.length;
    const sMap = new Map();
    const tMap = new Map();

    if( t.length == s.length){
        for( let i = 0; i < sizeS; i++){
            let nS = sMap.get(s[i]);
            let nT = tMap.get(t[i]);

            sMap.set(s[i], 1);
            tMap.set(t[i], 1);

            if( nS != null){
                sMap.delete(s[i]);
                sMap.set(s[i], nS+1);
            }
            if( nT != null){
                tMap.delete(t[i]);
                tMap.set(t[i], nT+1);
            }
        }
        for( let i = 0; i < sizeS; i++){
            let nS = sMap.get(s[i]);
            let nT = tMap.get(s[i]);

            if( nS != null && nS == nT){
                continue;
            }
            else{
                return false;
            }

        }
        return true;
    }
    else{
        return false;
    }
}}