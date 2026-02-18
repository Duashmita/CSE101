#ifndef LINKEDLIST_H
#define LINKEDLIST_H
#include
#include
using namespace std;
struct Node {
string word;
int count;
Node* next;
Node(string w) : word(w), count(1), next(NULL) {}
};
class LinkedList {
private:
Node* head;
void split(Node* source, Node** front, Node** back) {
Node* fast;
Node* slow;
slow = source;
fast = source->next;
while (fast != NULL) {
fast = fast->next;
if (fast != NULL) {
slow = slow->next;
fast = fast->next;
}
}
*front = source;
*back = slow->next;
slow->next = NULL;
}
Node* merge(Node* a, Node* b) {
if (a == NULL) return b;
if (b == NULL) return a;
Node* result = NULL;
// Case 1: 'a' has higher frequency -> Pick 'a'
if (a->count > b->count) {
result = a;
result->next = merge(a->next, b); // FIXED: Advance 'a', not 'b'
}
// Case 2: 'b' has higher frequency -> Pick 'b'
else if (a->count < b->count) {
result = b;
result->next = merge(a, b->next); // This was already correct
}
// Case 3: Counts are equal -> Check Alphabetical order
else {
if (a->word < b->word) {
result = a;
result->next = merge(a->next, b); // FIXED: Advance 'a'
} else {
// FIXED: Added missing 'else' block for when 'b' is alphabetically smaller
result = b;
result->next = merge(a, b->next);
}
}
return result;
}
void mergeSort(Node** headRef) {
Node* head = *headRef;
Node* a;
Node* b;
if ((head == NULL) || (head->next == NULL)) {
return;
}
split(head, &a, &b);
mergeSort(&a);
mergeSort(&b);
*headRef = merge(a, b);
}
public:
LinkedList() : head(NULL) {}
void addWord(string word) {
Node* current = head;
while (current != NULL) {
if (current->word == word) {
current->count++;
return;
}
current = current->next;
}
Node* newNode = new Node(word);
newNode->next = head;
head = newNode;
}
void sortList() {
mergeSort(&head);
}
string getKthword(int k) {
Node* current = head;
int count = 0;
while (current != NULL) {
if (count == k) {
return current->word;
}
count++;
current = current->next;
}
return "-";
}
~LinkedList() {
Node* current = head;
while (current != NULL) {
Node* next = current->next;
delete current;
current = next;
}
}
};
#endif