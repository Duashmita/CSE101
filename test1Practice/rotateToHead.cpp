void LinkedList::rotateToHead(int val){
    if (head == NULL) return;

    Node* valNode = curr;
    Node* beforeValNode = NULL;
    
    while(valNode != NULL && valNode->data != val){
        beforeValNode = valNode;
        valNode = valNode->next;
    }

    if (valNode == NULL) return;

    Node* tail = valNode;
    while(tail->next != NULL){
        tail = tail->next;
    }

    tail->next = head;
    head = valNode;
    beforeValNode->next = NULL;
}