import hashlib
import bisect

class Node:

    def __init__(self, host):
        self.host = host


class ConsistentHashing:

    def __init__(self):
        self.nodes = []
        self.keys = []
        self.total_slots = 1000
    
    def hash_fn(self, key: str):
        """
        hash_fn creates an integer equivalent of a SHA256 hash and
        takes a modulo with the total number of slots in hash space.
        """
        hsh = hashlib.sha256()
        
        # converting data into bytes and passing it to hash function
        hsh.update(bytes(key.encode('utf-8')))

        # converting the HEX digest into equivalent integer value
        return int(hsh.hexdigest(), 16) % self.total_slots

    def add_node(self, node: Node):
        
        if len(self.keys) == self.total_slots:
            raise Exception("hash space is full")
        
        key = self.hash_fn(node.host) # pass IP address
        
        # find the index where the key should be inserted in the keys array
        # this will be the index where the Node will be added in the
        # nodes array.
        index = bisect.bisect(self.keys, key)

        # if we have already seen the key i.e. node already is present
        # for the same key, we raise Collision Exception
        if index > 0 and self.keys[index - 1] == key:
            raise Exception("collision occurred")
        
        # perform data migration


        # insert the node_id and the key at the same `index` location.
        # this insertion will keep nodes and keys sorted w.r.t keys.
        self.nodes.insert(index, node)
        self.keys.insert(index, key)

        return key

    def remove_node(self, node: Node) -> int:
        """
        remove_node removes the node and returns the key
        from the hash space on which the node was placed.
        """

        # handling error when space is empty
        if len(self.keys) == 0:
            raise Exception("hash space is empty")

        key = self.hash_fn(node.host)

        # we find the index where the key would reside in the keys
        index = bisect.bisect_left(self.keys, key)

        # if key does not exist in the array we raise Exception
        if index >= len(self.keys) or self.keys[index] != key:
            raise Exception("node does not exist")
        
        # perform data migration


        # now that all sanity checks are done we popping the
        # keys and nodes at the index and thus removing the presence of the node.
        self.keys.pop(index)
        self.nodes.pop(index)

        return key

    def find(self, item: str) -> str:
        """
        Given an item, the function returns the node it is associated with.
        """
        key = self.hash_fn(item)
        print("key: ", key)

        # we find the first node to the right of this key
        # if bisect_right returns index which is out of bounds then
        # we circle back to the first in the array in a circular fashion.
        index = bisect.bisect_right(self.keys, key) % len(self.keys)

        # return the node present at the index
        return self.nodes[index]


node1 = Node(host="1")
node2 = Node(host="2")
node3 = Node(host="3")
node4 = Node(host="4")
node5 = Node(host="5")

ch = ConsistentHashing()
ch.add_node(node1)
ch.add_node(node2)
ch.add_node(node3)
ch.add_node(node4)
ch.add_node(node5)


for k, n in zip(ch.keys, ch.nodes):
    print(k, n.host)

print(ch.find("283").__dict__)

