Node* LinkedList::deleteLast(int val){
    if (head == NULL) return NULL;

    Node*curr = head;
    Node* prev = NULL;
    Node*  lastMatch = NULL;
    Node* blastMatch = NULL;

    while(curr != NULL) {
        if(curr-> data ==val){
            lastMatch = curr;
            blastMatch = prev;
        }
        prev = curr;
        curr = curr->next;
    }

    if (lastMatch == NULL) return NULL;

    if(lastMatch == head){
        head = head->next;
        return lastMatch;
    }

    blastMatch->next = lastMatch->next;
    return lastMatch;
}