class LRUCache {
    struct Node {
        int key, val;
        Node* prev = nullptr;
        Node* next = nullptr;
        Node(int k = 0, int v = 0) : key(k), val(v) {}
    };
    
    int cap;
    Node* head = new Node();
    Node* tail = new Node();
    std::unordered_map<int, Node*> map;

public:
    LRUCache(int capacity) {
        cap = capacity;
        head->next = tail;
        tail->prev = head;
    }
    
    int get(int key) {
        auto it = map.find(key);
        if (it == map.end()) return -1;

        Node* node = it->second;
        node->prev->next = node->next;
        node->next->prev = node->prev;
        node->prev = tail->prev;
        node->next = tail;
        tail->prev->next = node;
        tail->prev = node;
        
        return node->val;
    }
    
    void put(int key, int value) {
        if (get(key) != -1) {
            map[key]->val = value;
            return;
        }

        if (cap == 0) {
            Node* lru = head->next;
            head->next = lru->next;
            lru->next->prev = head;
            map.erase(lru->key);
            delete lru;
            cap++;
        }

        Node* node = new Node(key, value);
        map[key] = node;
        tail->prev->next = node;
        node->prev = tail->prev;
        tail->prev = node;
        node->next = tail;
        cap--;
    }
};

/**
 * Your LRUCache object will be instantiated and called as such:
 * LRUCache* obj = new LRUCache(capacity);
 * int param_1 = obj->get(key);
 * obj->put(key,value);
 */