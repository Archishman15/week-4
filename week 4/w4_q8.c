#include <stdio.h>
#include <stdlib.h>

struct Node {
    int data;
    struct Node* next;
};

struct Node* pairwiseSwap(struct Node* head) {
    if (!head || !head->next) return head;
    struct Node* prev = head;
    struct Node* curr = head->next;
    head = curr;
    while (1) {
        struct Node* next = curr->next;
        curr->next = prev;
        if (!next || !next->next) {
            prev->next = next;
            break;
        }
        prev->next = next->next;
        prev = next;
        curr = prev->next;
    }
    return head;
}
