#include <stdio.h>
#include <stdlib.h>

struct Node {
    int data;
    struct Node* prev;
    struct Node* next;
};

struct Node* deleteNode(struct Node* head, int x) {
    if (!head) return NULL;
    struct Node* temp = head;
    int i = 1;
    while (temp && i < x) {
        temp = temp->next;
        i++;
    }
    if (!temp) return head;
    if (temp->prev) temp->prev->next = temp->next;
    else head = temp->next;
    if (temp->next) temp->next->prev = temp->prev;
    free(temp);
    return head;
}
