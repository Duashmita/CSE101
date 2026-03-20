void LinkedList::reverseTail(int val){
    if (head == NULL) return;

    Node* temp = head;
    int len = 0;

    while (temp != NULL){
        len++;
        temp = temp->next;
    }

    if(val >= len){
        Node* curr = head;
        Node * prev = NULL;
        Node* nect = NULL;

        while (curr!= NULL){
            nect = curr->next;
            curr->next = prev;
            prev = curr;
            curr = nect;
        }

        head = prev;
        return;
    }

    Node *bRev = head;

    for(int i = 0; i < len -val -1 ; i++){
        bRev = bRev->next;
    }

    if(val >= len){
        Node* curr = bRev->next;
        Node * prev = NULL;
        Node* nect = NULL;

        while (curr!= NULL){
            nect = curr->next;
            curr->next = prev;
            prev = curr;
            curr = nect;
        }

    }

    bRev->next = prev;
}