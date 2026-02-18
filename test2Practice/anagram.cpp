//lemme write the anagram code, 



List Anagram(input_str){
    List anagramList;
    stack <Pair> b;

    Pair start;
    start.inStr = input_str;
    start.outStr = "";
    b.push(start);

    while(!b().empty()){
        Pair curr = b.top();
        b.pop();

        if (curr.inStr.empty()){
            anagramList.insert(curr.outStr);
        }

        else{
            for(size_t i = 0; i < curr.inStr.length(); i++){
                Pair next;
                next.outStr = curr.outStr + curr.inStr[i];

                //removing the ith character from inStr
                string temp = curr.inStr;
                temp.erase(i,1);
                next.inStr = temp;

                b.push(next);
            }

        }
    }

    return anagramList;
}

