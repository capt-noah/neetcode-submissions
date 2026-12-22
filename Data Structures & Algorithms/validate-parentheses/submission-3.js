class Stack {
    constructor() {
        this.items = [];
    }

    // Add a number to the stack
    push(number) {
        this.items.push(number);
    }

    // Take the top number off the stack
    pop() {
        if (this.items.length === 0) 
            return "Oops, the stack is empty!";
        return this.items.pop();
    }

    // See what the top number is
    peek() {
        return this.items[this.items.length - 1];
    }

    // Check if the stack is empty
    isEmpty() {
        return this.items.length === 0;
    }

    // Find out how many items are in the stack
    size() {
        return this.items.length;
    }
}
class Solution {
    /**
     * @param {string} s
     * @return {boolean}
     */
    isValid(s) {
        let myStack = new Stack();
        const myMap = new Map();

        myMap.set(")", "(");
        myMap.set("}", "{");
        myMap.set("]", "[");

        
        let size = s.length;

        for( let i = 0; i < size; i++){
            let p = myMap.get(s[i]);

            if(p){
                if( myStack.peek() == p){
                    myStack.pop();
                }
                else{
                    return false;
                }
            }
            else{
                myStack.push(s[i]);
            }
        }

        if( myStack.peek() == null){
            return true;
        }
        else{
            return false;
        }
    }
}
