# Linked list Python
This project implements a singly linked list in Python, with methods to add, remove, and manipulate nodes.
## 📌 Content
- ```Node``` : class representing a node in the list.
- ```LinkedList``` : class representing the linked list and its operations.
## ⚙️ Main Features
### Insertion:
 - ```insert_on_top()``` : insert a new element at the beginning of the list.
 - ```append()``` : add a new element at the end of the list.
 - ```insert()``` : insert an element at a given position.
 - ```insert_after()``` : insert a new element after a given value.
 - ```insert_before()``` : insert a new element before a given value.
### Deletion
 - ```remove()``` : remove an element by index.
 - ```delete()``` : remove an element by its value.
 - ```clear()```: clear the entire list.
### Utilities
 - You can use the function ```print()``` to display the node's values, and the function ```len()``` to return the length of the linked list.
 ```python
 # Example:

 l=LinkedList()
 l.append('v1') 
 l.append('v2')
 l.insert_on_top('v0')
 print(l)
 print(len(l))
 ```
 ```bash
 # Result:
 
 v0 --> v1 --> v2 --> None
 3 
 ```
## ⚠️ Notes
 - If the list is empty or a value/index is not found, an exception will be raised.
 - the functions ```insert()```, ```insert_after```, ```insert_before``` take two inputs:  
  ```python
  insert('value to insert', 'index')
  insert_after('value to insert', 'the given value')
  insert_before('value to insert', 'the given value')