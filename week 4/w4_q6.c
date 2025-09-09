#include <stdio.h>
#include <stdlib.h>

struct Node {
    int data;
    struct Node* next;
};

struct Node* insertSorted(struct Node* head, int data) {
    struct Node* newNode = (struct Node*)malloc(sizeof(struct Node));
    newNode->data = data;
    if (!head) {
        newNode->next = newNode;
        return newNode;
    }
    struct Node* current = head;
    if (data <= head->data) {
        while (current->next != head) current = current->next;
        current->next = newNode;
        newNode->next = head;
        return newNode;
    }
    while (current->next != head && current->next->data < data)
        current = current->next;
    newNode->next = current->next;
    current->next = newNode;
    return head;
}
