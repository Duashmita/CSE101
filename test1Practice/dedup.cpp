void LinkedList::dedup(){
    if (head==NULL) return;

    Node* curr = head;

    while(curr != NULL){
        Node *run = head;

        while (run->next != NULL){
            if(run->next->data == curr->data){
                Node* dup = run->next;
                run->next = run->next->next;
                delete dup;
            }
            else run = run->next
        }

        curr = curr->next;
    }
}